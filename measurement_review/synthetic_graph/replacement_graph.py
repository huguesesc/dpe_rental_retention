"""Audit explicit certificate replacement declarations. Synthetic demonstration; no external I/O."""
import json
import re
from collections import Counter, defaultdict, deque

TAG = re.compile(r"SYN-[A-Z0-9-]+\Z")
ID, PREV = "numero_dpe", "dpe_a_remplacer"

def check_id(value):
    if not isinstance(value, str) or not TAG.fullmatch(value):
        raise ValueError("use fictitious SYN- identifiers only")

def audit(rows):
    observed, nodes, indeg = set(), set(), Counter()
    parents, children, neighbours, flags = (defaultdict(set) for _ in range(4))
    sightings = Counter()
    tags = defaultdict(set)
    for row in rows:
        new = row[ID]
        check_id(new)
        observed.add(new)
        nodes.add(new)
        sightings[new] += 1
        if PREV not in row:
            tags[new].add("field_absent")
            continue
        old = row[PREV]
        if old is None or old == "":
            tags[new].add("blank")
            continue
        check_id(old)
        tags[new].add("populated")
        nodes.add(old)
        parents[new].add(old)
        children[old].add(new)
        neighbours[new].add(old)
        neighbours[old].add(new)
    for n in nodes:
        if n not in observed: flags[n].add("referenced_predecessor_not_in_extract")
        if len(children[n]) > 1: flags[n].add("multiple_declared_successors")
        if len(parents[n]) > 1: flags[n].add("conflicting_predecessor_values")
        if n in parents[n]: flags[n].add("self_reference")
        if "field_absent" in tags[n]: flags[n].add("predecessor_column_unavailable")
        if "blank" in tags[n] and "populated" in tags[n]: flags[n].add("blank_and_populated_across_rows")
        indeg[n] = len(parents[n])
    result = []
    remaining = set(nodes)
    # O(V+E) graph traversal excluding deterministic sorting for interchange.
    for seed in sorted(nodes):
        if seed not in remaining:
            continue
        component, todo = set(), [seed]
        remaining.remove(seed)
        while todo:
            cur = todo.pop()
            component.add(cur)
            for x in neighbours[cur]:
                if x in remaining:
                    remaining.remove(x)
                    todo.append(x)
        gate = set().union(*(flags[n] for n in component))
        ready = deque(n for n in component if not indeg[n])
        popped = 0
        while ready:
            n = ready.popleft()
            popped += 1
            for child in children[n]:
                indeg[child] -= 1
                if not indeg[child]: ready.append(child)
        if popped != len(component):
            gate.add("directed_cycle_in_component")
        edges = sorted([old, new] for old in component for new in children[old])
        status = "review" if gate else ("observed_replacement_chain" if edges else "no_recorded_replacement_edge")
        ends = sorted(n for n in component if not children[n]) if status == "observed_replacement_chain" else []
        result.append(dict(observed_certificates=sorted(component & observed), edges_old_to_new=edges,
                           absent_predecessors=sorted(component - observed), flags=sorted(gate),
                           affected_nodes={n: sorted(flags[n]) for n in sorted(component) if flags[n]},
                           status=status, observed_chain_terminal=ends[0] if len(ends) == 1 else None))
    return dict(observed_rows=sum(sightings.values()), distinct_observed_certificates=len(observed),
                repeated_certificate_rows=sum(v-1 for v in sightings.values()), components=result,
                limits=["Only recorded replacement links; null is not independent recertification.",
                        "A chain terminal is relative to this extract, not proof of current validity.",
                        "No dwelling identity, inspection, renovation, attestation use, or rental outcome established."])

if __name__ == "__main__":
    import sys
    with open(sys.argv[1], encoding="utf-8") as f:
        print(json.dumps(audit(json.load(f)), indent=2, ensure_ascii=False))
