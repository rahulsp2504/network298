## Project Background: Software as a Network

### 1. What is LLVM IR?

Before a C program becomes a binary (`.exe`), the Clang compiler turns it into **LLVM IR (Intermediate Representation)**.

* **The "Middle Ground":** It is more readable than assembly but more structured than C.
* **SSA (Static Single Assignment):** Every variable is assigned exactly once (e.g., `%1`, `%2`). This makes it very easy to track exactly where a value comes from and where it goes.
* **Our Role:** We treat this IR as our **raw dataset**. Instead of "running" the code, we are analyzing its structural blueprint.

### 2. What is the "Sea of Nodes"?

Most compilers look at code as a list of instructions in "Basic Blocks" (Control Flow Graph). However, the **Sea of Nodes** approach (used by high-performance compilers like GraalVM) is different:

* **The Concept:** It removes the "lines of code" entirely. Every instruction (like `add` or `mul`) is a node floating in a "sea."
* **The Connections:** Nodes are held together by **dependencies**.
* **Data Edges:** "I need the result of that load to do this multiply."
* **Control Edges:** "I cannot execute until this loop header says I can."


* **Unified Graph:** It combines logic (Control) and math (Data) into one single, massive directed graph.


### 3. Network Science Project?

We are applying **Network Science metrics** to software to find things that traditional profiling (like timing a program) might miss.

#### **The Mapping:**

* **Nodes:** Every LLVM instruction (the "work") and every Region/Label (the "logic").
* **Edges:** Directed links representing the flow of information or permission to execute.
* **Network Motifs:** Recurring patterns like "Loops" (cycles) or "Pipelines" (linear chains).

#### **The Analytics We Are Using:**

* **Betweenness Centrality:** We use this to find "Gatekeeper" instructions. If a node has high centrality, it means a huge amount of the program's data flow passes through it.


* **Hub Detection:** Identifying "Region" nodes (like loop headers) that control a high number of outgoing edges (**Out-Degree**).
* **Graph Topology:** Comparing different algorithms (like Matrix Multiply vs. Vector Add) to see how their "Network Fingerprint" differs.

---
In this project, we aren't just looking at code; we are looking at the **topology of logic**. By treating the Sea of Nodes as a scale-free network, we can mathematically pinpoint performance bottlenecks and architectural complexity using the same tools people use to analyze social networks or the power grid.

