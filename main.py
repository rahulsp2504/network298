import networkx as nx
import matplotlib.pyplot as plt
import re


def build_advanced_sea(filename):
    G = nx.DiGraph()
    current_block = None

    with open(filename, "r") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            # 1. Capture Region Nodes via labels and "preds"
            # Format: 10:   ; preds = %4, %13
            label_match = re.match(r"^(\d+):", line)
            if label_match:
                current_block = label_match.group(1)
                node_id = f"region_{current_block}"
                G.add_node(node_id, type="Region", color="purple")

                # Use the comments to find In-Nodes for this Region
                if "; preds =" in line:
                    preds = re.findall(r"%(\d+)", line.split("; preds =")[1])
                    for p in preds:
                        G.add_edge(f"region_{p}", node_id, type="control")
                continue

            # 2. Capture Instructions (Data Nodes)
            instr_match = re.search(r"%(\d+)\s*=\s*(\w+)", line)
            if instr_match:
                node_id = f"instr_{instr_match.group(1)}"
                op_type = instr_match.group(2)
                G.add_node(
                    node_id,
                    type=op_type,
                    color="skyblue" if op_type != "phi" else "orange",
                )

                # Add Control dependency: This node belongs to the current Region
                if current_block:
                    G.add_edge(f"region_{current_block}", node_id, type="control_dep")

                # Add Data dependencies (In-Nodes)
                operands = re.findall(r"%(\d+)", line.split("=")[1])
                for op in operands:
                    G.add_edge(f"instr_{op}", node_id, type="data")

    return G


G = build_advanced_sea("test.ll")


# --- PRINT ALL NODES IN THE SEA ---
print(
    f"{'Node ID':<15} | {'Type':<12} | {'In-Nodes (Inputs)':<30} | {'Out-Nodes (Users)'}"
)
print("-" * 100)

# Sort nodes so regions and instructions are grouped
for node in sorted(G.nodes()):
    node_data = G.nodes[node]
    node_type = node_data.get("type", "N/A")

    # Get neighbors
    inputs = list(G.predecessors(node))
    outputs = list(G.successors(node))

    # Format the lists for cleaner printing
    in_str = ", ".join(inputs) if inputs else "None (Source)"
    out_str = ", ".join(outputs) if outputs else "None (Sink)"

    print(f"{node:<15} | {node_type:<12} | {in_str:<30} | {out_str}")


# Visualization
colors = [G.nodes[n].get("color", "gray") for n in G.nodes]
nx.draw(G, with_labels=True, node_color=colors, node_size=1000, font_size=8)
plt.show()
