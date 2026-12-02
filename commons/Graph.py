import logging
import os

logging = logging.getLogger(__name__)
logging.root.setLevel(os.environ.get("LOG_LEVEL", "INFO"))

class Graph:
    """A simple directed graph implementation using adjacency list representation."""

    def __init__(self):
        self.graph = {}

    @property
    def nodes(self):
        """Return all nodes in the graph."""
        return list(self.graph.keys())
    
    @property
    def edges(self):
        """Return all edges in the graph as (node1, node2) tuples."""
        edge_list = []
        for node1 in self.graph:
            for node2 in self.graph[node1]:
                edge_list.append((node1, node2))
        return edge_list

    def add_node(self, node):
        """Add a node to the graph."""
        if node not in self.graph:
            self.graph[node] = {}

    def add_edge(self, node1, node2, weight=1):
        """Add a directed edge from node1 to node2 with a given weight."""
        self.add_node(node1)
        self.add_node(node2)
        self.graph[node1][node2] = weight
    
    def remove_edge(self, node1, node2):
        """Remove the directed edge from node1 to node2."""
        if node1 in self.graph and node2 in self.graph[node1]:
            del self.graph[node1][node2]
    
    def remove_node(self, node):
        """Remove a node and all associated edges."""
        if node in self.graph:
            del self.graph[node]
        for n in self.graph:
            if node in self.graph[n]:
                del self.graph[n][node]

    def get_neighbors(self, node):
        """Get all neighbors of a given node."""
        try:
            return self.graph[node]
        except KeyError:
            raise ValueError(f"Node {node} not found in the graph.")
    
    def dikjstra(self, start_node):
        """Dijkstra's algorithm to find the shortest path from start_node to all other nodes."""
        raise NotImplementedError("Dijkstra's algorithm is not implemented yet.")

    def _BFS_dummy(self, start_node):
        """
            Breadth-First Search traversal from start_node using a queue.
        """
        raise NotImplementedError("BFS traversal is not implemented yet.")
    
    def _BFS_recursive(self, start_node):
        """Recursive Breadth-First Search traversal from start_node using recursion.
        https://www.youtube.com/watch?v=cS-198wtfj0"""
        raise NotImplementedError("Recursive BFS traversal is not implemented yet.")
    
    def BFS(self, start_node):
        """
            Iterative Breadth-First Search traversal from start_node
            Best for shortest path in unweighted graphs, look for all nodes layer by layer.
        """
        return self._BFS_dummy(start_node)
    
    def _DFS_dummy(self, start_node):
        """
            Depth-First Search traversal from start_node using a stack.
        """
        stack = [start_node]
        visited = set()

        while stack:
            node = stack.pop()
            if node in visited:
                continue
            for neighbor in self.get_neighbors(node).keys():
                if neighbor not in visited and neighbor not in stack:
                    stack.append(neighbor)
                    logging.debug(f"For node {node}, stack updated: {stack}")
            visited.add(node)
        return visited

    def _DFS_recursive(self, start_node):
        """Recursive Depth-First Search traversal from start_node using recursion.
        https://www.youtube.com/watch?v=7fujbpJ0LB4"""
        raise NotImplementedError("Recursive DFS traversal is not implemented yet.")
    
    def DFS(self, start_node):
        """
            Iterative Depth-First Search traversal from start_node.
            Best for pathfinding in mazes, exploring all possibilities, backtracking.
        """
        if start_node not in self.graph:
            raise ValueError(f"Node {start_node} not found in the graph.")
        return self._DFS_dummy(start_node)


    def connected_components(self):
        """
            Find all connected components in the graph.
            A connected component is a subgraph where any two nodes are connected to each other by paths.
        """
        visited = set()
        components = []

        for node in self.nodes:
            if node not in visited:
                component = self.DFS(node)
                components.append(component)
                visited.update(component)
        
        return components
    
    def is_connected(self):
        """
            Check if the graph is fully connected.
            A graph is connected if there is a path between every pair of nodes.
        """
        if not self.nodes:
            return True  # An empty graph is considered connected

        # Take an arbitrary starting node
        start_node = self.nodes[0]
        visited = self.DFS(start_node)

        return len(visited) == len(self.nodes)

### VIZ METHODS : AI GENERATED ###
    def _compute_layout(self, layout="circular", iterations=50):
        """
        Compute node positions for visualization.
        
        Args:
            layout (str): Layout algorithm - 'circular', 'spring', 'grid', or 'hierarchical'
            iterations (int): Number of iterations for spring layout
            
        Returns:
            dict: Node positions as {node: (x, y)}
        """
        import math
        
        nodes = self.nodes
        n = len(nodes)
        positions = {}
        
        if layout == "circular":
            # Arrange nodes in a circle
            for i, node in enumerate(nodes):
                angle = 2 * math.pi * i / n
                positions[node] = (math.cos(angle), math.sin(angle))
                
        elif layout == "grid":
            # Arrange nodes in a grid
            cols = int(math.ceil(math.sqrt(n)))
            for i, node in enumerate(nodes):
                row = i // cols
                col = i % cols
                positions[node] = (col, -row)
                
        elif layout == "hierarchical":
            # Try to arrange in layers based on connectivity
            # Simple version: nodes with no incoming edges at top
            incoming = {node: 0 for node in nodes}
            for node in nodes:
                for neighbor in self.graph[node]:
                    incoming[neighbor] += 1
            
            # Group by number of incoming edges
            layers = {}
            for node in nodes:
                level = incoming[node]
                if level not in layers:
                    layers[level] = []
                layers[level].append(node)
            
            y = 0
            for level in sorted(layers.keys()):
                layer_nodes = layers[level]
                for i, node in enumerate(layer_nodes):
                    x = i - len(layer_nodes) / 2
                    positions[node] = (x, -y)
                y += 1
                
        else:  # spring layout (force-directed)
            # Initialize positions randomly
            import random
            random.seed(42)
            for node in nodes:
                positions[node] = (random.uniform(-1, 1), random.uniform(-1, 1))
            
            # Force-directed layout using simple spring model
            k = 1.0 / math.sqrt(n)  # Optimal distance
            
            for _ in range(iterations):
                forces = {node: [0.0, 0.0] for node in nodes}
                
                # Repulsive forces between all pairs
                for i, node1 in enumerate(nodes):
                    for node2 in nodes[i+1:]:
                        dx = positions[node1][0] - positions[node2][0]
                        dy = positions[node1][1] - positions[node2][1]
                        dist = math.sqrt(dx*dx + dy*dy) + 0.01
                        
                        # Repulsion
                        force = k * k / dist
                        forces[node1][0] += force * dx / dist
                        forces[node1][1] += force * dy / dist
                        forces[node2][0] -= force * dx / dist
                        forces[node2][1] -= force * dy / dist
                
                # Attractive forces for connected nodes
                for node in nodes:
                    for neighbor in self.graph[node]:
                        dx = positions[node][0] - positions[neighbor][0]
                        dy = positions[node][1] - positions[neighbor][1]
                        dist = math.sqrt(dx*dx + dy*dy) + 0.01
                        
                        # Attraction
                        force = dist * dist / k
                        forces[node][0] -= force * dx / dist
                        forces[node][1] -= force * dy / dist
                        forces[neighbor][0] += force * dx / dist
                        forces[neighbor][1] += force * dy / dist
                
                # Update positions
                for node in nodes:
                    positions[node] = (
                        positions[node][0] + forces[node][0] * 0.1,
                        positions[node][1] + forces[node][1] * 0.1
                    )
        
        return positions

    def visualize(self, output_file="graph.png", layout="circular", 
                  node_size=500, font_size=12, show_weights=True, 
                  figsize=(12, 8), dpi=300):
        """
        Create a visual graph representation using matplotlib.
        
        Args:
            output_file (str): Path to save the image (supports .png, .pdf, .svg). Default "graph.png"
            layout (str): Graph layout algorithm. Options: 'circular', 'spring', 'grid', 'hierarchical'. 
                         Default 'circular'
            node_size (int): Size of nodes in points. Default 500
            font_size (int): Font size for node labels. Default 12
            show_weights (bool): Whether to display edge weights. Default True
            figsize (tuple): Figure size (width, height) in inches. Default (12, 8)
            dpi (int): Resolution in dots per inch. Default 300
        
        Returns:
            str: Path to the saved image file
            
        Requires: pip install matplotlib
        """
        try:
            import matplotlib.pyplot as plt
            import matplotlib.patches as mpatches
        except ImportError:
            raise ImportError(
                "matplotlib is required for graph visualization.\n"
                "Install it with: pip install matplotlib"
            )
        
        if not self.nodes:
            print("Cannot visualize empty graph")
            return None
        
        # Compute node positions
        positions = self._compute_layout(layout)
        
        # Create figure
        fig, ax = plt.subplots(figsize=figsize)
        
        # Draw edges
        for node, neighbors in self.graph.items():
            for neighbor, weight in neighbors.items():
                x1, y1 = positions[node]
                x2, y2 = positions[neighbor]
                
                # Draw edge line
                ax.plot([x1, x2], [y1, y2], 'gray', linewidth=1.5, zorder=1, alpha=0.6)
                
                # Draw arrow
                dx = x2 - x1
                dy = y2 - y1
                length = (dx**2 + dy**2)**0.5
                if length > 0:
                    # Arrow at 80% along the edge
                    arrow_pos = 0.8
                    arrow_x = x1 + dx * arrow_pos
                    arrow_y = y1 + dy * arrow_pos
                    
                    # Normalize direction
                    dx_norm = dx / length * 0.05
                    dy_norm = dy / length * 0.05
                    
                    ax.arrow(arrow_x - dx_norm, arrow_y - dy_norm, dx_norm, dy_norm,
                            head_width=0.08, head_length=0.08, fc='gray', ec='gray', 
                            zorder=2, alpha=0.8)
                
                # Draw weight label
                if show_weights and weight != 1:
                    mid_x = (x1 + x2) / 2
                    mid_y = (y1 + y2) / 2
                    ax.text(mid_x, mid_y, str(weight), fontsize=font_size-2, 
                           bbox=dict(boxstyle='round,pad=0.3', facecolor='white', 
                                   edgecolor='none', alpha=0.8),
                           ha='center', va='center', zorder=3)
        
        # Draw nodes
        for node, (x, y) in positions.items():
            # Draw node circle
            circle = mpatches.Circle((x, y), 0.15, color='lightblue', 
                                    ec='black', linewidth=2, zorder=4)
            ax.add_patch(circle)
            
            # Draw node label
            ax.text(x, y, str(node), fontsize=font_size, fontweight='bold',
                   ha='center', va='center', zorder=5)
        
        # Set axis properties
        ax.set_aspect('equal')
        ax.axis('off')
        
        # Add title
        plt.title(f"Graph Visualization ({len(self.nodes)} nodes, {len(self.edges)} edges)", 
                 fontsize=font_size+4, fontweight='bold', pad=20)
        
        # Adjust limits with padding
        x_coords = [pos[0] for pos in positions.values()]
        y_coords = [pos[1] for pos in positions.values()]
        padding = 0.5
        ax.set_xlim(min(x_coords) - padding, max(x_coords) + padding)
        ax.set_ylim(min(y_coords) - padding, max(y_coords) + padding)
        
        plt.tight_layout()
        
        # Save the figure
        plt.savefig(output_file, dpi=dpi, bbox_inches='tight')
        plt.close()
        
        print(f"Graph visualization saved to {output_file}")
        return output_file
    
if __name__ == "__main__":
    # Example usage
    g = Graph()
    g.add_edge(0, 1)
    g.add_edge(0, 2)
    g.add_edge(1, 2)
    g.add_edge(2, 0)
    g.add_edge(2, 3)

    g.visualize()