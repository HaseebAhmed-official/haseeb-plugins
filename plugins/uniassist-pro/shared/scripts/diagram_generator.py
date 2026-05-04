"""
UniAssist Pro — Diagram Generator
Generate SVG diagrams for common CS/IT concepts.

Usage:
    from diagram_generator import DiagramGenerator
    dg = DiagramGenerator()

    # Network topology
    svg = dg.mesh_topology(n_devices=5, labels=["A","B","C","D","E"])
    svg = dg.star_topology(n_devices=6, center_label="Switch")
    svg = dg.bus_topology(n_devices=5)
    svg = dg.ring_topology(n_devices=5)

    # Protocol stack
    svg = dg.tcp_ip_stack()
    svg = dg.osi_model()

    # Generic flowchart
    svg = dg.flowchart(steps=["Start", "Process", "Decision", "End"])

All methods return SVG strings that can be embedded in documents or displayed via show_widget.
"""

import math


BLUE = "#1F3864"
LIGHT_BLUE = "#D6E4F0"
BLACK = "#000000"
WHITE = "#FFFFFF"
BORDER = "#8DB4E2"


class DiagramGenerator:
    """Generate SVG diagrams for CS/IT coursework."""

    def mesh_topology(self, n_devices=5, labels=None, width=400, height=400):
        """Generate a mesh topology diagram with all devices interconnected."""
        if labels is None:
            labels = [f"D{i+1}" for i in range(n_devices)]

        cx, cy = width / 2, height / 2
        radius = min(width, height) * 0.35
        positions = []
        for i in range(n_devices):
            angle = (2 * math.pi * i / n_devices) - math.pi / 2
            x = cx + radius * math.cos(angle)
            y = cy + radius * math.sin(angle)
            positions.append((x, y))

        lines = []
        for i in range(n_devices):
            for j in range(i + 1, n_devices):
                x1, y1 = positions[i]
                x2, y2 = positions[j]
                lines.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{BORDER}" stroke-width="1.5"/>')

        nodes = []
        for i, (x, y) in enumerate(positions):
            label = labels[i] if i < len(labels) else f"D{i+1}"
            nodes.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="22" fill="{BLUE}" stroke="{BORDER}" stroke-width="2"/>')
            nodes.append(f'<text x="{x:.1f}" y="{y + 5:.1f}" text-anchor="middle" fill="{WHITE}" font-family="Arial" font-size="11" font-weight="bold">{label}</text>')

        title = f'<text x="{cx}" y="{height - 10}" text-anchor="middle" fill="{BLACK}" font-family="Arial" font-size="13" font-weight="bold">Mesh Topology ({n_devices} devices, {n_devices*(n_devices-1)//2} cables)</text>'

        return f'<svg viewBox="0 0 {width} {height}" xmlns="http://www.w3.org/2000/svg">\n' + '\n'.join(lines) + '\n' + '\n'.join(nodes) + '\n' + title + '\n</svg>'

    def star_topology(self, n_devices=6, center_label="Hub", width=400, height=400):
        """Generate a star topology diagram with a central device."""
        cx, cy = width / 2, height / 2 - 15
        radius = min(width, height) * 0.35
        positions = []
        for i in range(n_devices):
            angle = (2 * math.pi * i / n_devices) - math.pi / 2
            x = cx + radius * math.cos(angle)
            y = cy + radius * math.sin(angle)
            positions.append((x, y))

        lines = []
        for x, y in positions:
            lines.append(f'<line x1="{cx:.1f}" y1="{cy:.1f}" x2="{x:.1f}" y2="{y:.1f}" stroke="{BORDER}" stroke-width="2"/>')

        nodes = []
        # Center node (larger)
        nodes.append(f'<rect x="{cx-30}" y="{cy-18}" width="60" height="36" rx="6" fill="{BLUE}" stroke="{BORDER}" stroke-width="2"/>')
        nodes.append(f'<text x="{cx}" y="{cy+5}" text-anchor="middle" fill="{WHITE}" font-family="Arial" font-size="11" font-weight="bold">{center_label}</text>')

        # Outer nodes
        for i, (x, y) in enumerate(positions):
            nodes.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="20" fill="{LIGHT_BLUE}" stroke="{BORDER}" stroke-width="2"/>')
            nodes.append(f'<text x="{x:.1f}" y="{y + 4:.1f}" text-anchor="middle" fill="{BLUE}" font-family="Arial" font-size="10" font-weight="bold">PC{i+1}</text>')

        title = f'<text x="{cx}" y="{height - 10}" text-anchor="middle" fill="{BLACK}" font-family="Arial" font-size="13" font-weight="bold">Star Topology ({n_devices} devices)</text>'

        return f'<svg viewBox="0 0 {width} {height}" xmlns="http://www.w3.org/2000/svg">\n' + '\n'.join(lines) + '\n' + '\n'.join(nodes) + '\n' + title + '\n</svg>'

    def bus_topology(self, n_devices=5, labels=None, width=500, height=200):
        """Generate a bus topology diagram."""
        if labels is None:
            labels = [f"PC{i+1}" for i in range(n_devices)]

        bus_y = height * 0.5
        margin = 60
        spacing = (width - 2 * margin) / (n_devices - 1) if n_devices > 1 else 0

        # Bus line
        svg_parts = [f'<line x1="{margin - 20}" y1="{bus_y}" x2="{width - margin + 20}" y2="{bus_y}" stroke="{BLUE}" stroke-width="4"/>']

        # Terminators
        svg_parts.append(f'<rect x="{margin - 30}" y="{bus_y - 8}" width="12" height="16" fill="{BLUE}" rx="2"/>')
        svg_parts.append(f'<rect x="{width - margin + 18}" y="{bus_y - 8}" width="12" height="16" fill="{BLUE}" rx="2"/>')

        # Devices
        for i in range(n_devices):
            x = margin + i * spacing
            label = labels[i] if i < len(labels) else f"PC{i+1}"
            # Drop line
            svg_parts.append(f'<line x1="{x}" y1="{bus_y}" x2="{x}" y2="{bus_y - 40}" stroke="{BORDER}" stroke-width="2"/>')
            # Device
            svg_parts.append(f'<circle cx="{x}" cy="{bus_y - 50}" r="18" fill="{LIGHT_BLUE}" stroke="{BORDER}" stroke-width="2"/>')
            svg_parts.append(f'<text x="{x}" y="{bus_y - 46}" text-anchor="middle" fill="{BLUE}" font-family="Arial" font-size="9" font-weight="bold">{label}</text>')

        title = f'<text x="{width/2}" y="{height - 8}" text-anchor="middle" fill="{BLACK}" font-family="Arial" font-size="13" font-weight="bold">Bus Topology</text>'

        return f'<svg viewBox="0 0 {width} {height}" xmlns="http://www.w3.org/2000/svg">\n' + '\n'.join(svg_parts) + '\n' + title + '\n</svg>'

    def ring_topology(self, n_devices=5, labels=None, width=400, height=400):
        """Generate a ring topology diagram."""
        if labels is None:
            labels = [f"PC{i+1}" for i in range(n_devices)]

        cx, cy = width / 2, height / 2 - 15
        radius = min(width, height) * 0.32
        positions = []
        for i in range(n_devices):
            angle = (2 * math.pi * i / n_devices) - math.pi / 2
            x = cx + radius * math.cos(angle)
            y = cy + radius * math.sin(angle)
            positions.append((x, y))

        lines = []
        for i in range(n_devices):
            x1, y1 = positions[i]
            x2, y2 = positions[(i + 1) % n_devices]
            lines.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{BORDER}" stroke-width="2"/>')

        nodes = []
        for i, (x, y) in enumerate(positions):
            label = labels[i] if i < len(labels) else f"PC{i+1}"
            nodes.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="22" fill="{LIGHT_BLUE}" stroke="{BORDER}" stroke-width="2"/>')
            nodes.append(f'<text x="{x:.1f}" y="{y + 4:.1f}" text-anchor="middle" fill="{BLUE}" font-family="Arial" font-size="10" font-weight="bold">{label}</text>')

        title = f'<text x="{cx}" y="{height - 10}" text-anchor="middle" fill="{BLACK}" font-family="Arial" font-size="13" font-weight="bold">Ring Topology ({n_devices} devices)</text>'

        return f'<svg viewBox="0 0 {width} {height}" xmlns="http://www.w3.org/2000/svg">\n' + '\n'.join(lines) + '\n' + '\n'.join(nodes) + '\n' + title + '\n</svg>'

    def tcp_ip_stack(self, width=350, height=300):
        """Generate a TCP/IP protocol stack diagram."""
        layers = [
            ("Application", "HTTP, SMTP, FTP, DNS"),
            ("Transport", "TCP, UDP"),
            ("Network", "IP, ICMP, ARP"),
            ("Data Link", "Ethernet, Wi-Fi"),
            ("Physical", "Bits on the wire"),
        ]
        return self._layer_stack(layers, "TCP/IP Protocol Suite", width, height)

    def osi_model(self, width=350, height=420):
        """Generate an OSI 7-layer model diagram."""
        layers = [
            ("Application", "User interface"),
            ("Presentation", "Encryption, compression"),
            ("Session", "Session management"),
            ("Transport", "Segments, TCP/UDP"),
            ("Network", "Packets, routing"),
            ("Data Link", "Frames, MAC"),
            ("Physical", "Bits, signals"),
        ]
        return self._layer_stack(layers, "OSI Model", width, height)

    def _layer_stack(self, layers, title, width, height):
        """Generic layer stack diagram."""
        margin_top = 35
        margin_bottom = 30
        layer_height = (height - margin_top - margin_bottom) / len(layers)
        box_width = width * 0.85
        x_start = (width - box_width) / 2

        parts = []
        for i, (name, desc) in enumerate(layers):
            y = margin_top + i * layer_height
            fill = BLUE if i == 0 else (LIGHT_BLUE if i % 2 == 0 else WHITE)
            text_color = WHITE if i == 0 else BLUE

            parts.append(f'<rect x="{x_start}" y="{y}" width="{box_width}" height="{layer_height - 3}" rx="4" fill="{fill}" stroke="{BORDER}" stroke-width="1.5"/>')
            parts.append(f'<text x="{width/2}" y="{y + layer_height/2 - 4}" text-anchor="middle" fill="{text_color}" font-family="Arial" font-size="12" font-weight="bold">{name}</text>')
            parts.append(f'<text x="{width/2}" y="{y + layer_height/2 + 10}" text-anchor="middle" fill="{text_color}" font-family="Arial" font-size="9" opacity="0.7">{desc}</text>')

        title_svg = f'<text x="{width/2}" y="22" text-anchor="middle" fill="{BLACK}" font-family="Arial" font-size="14" font-weight="bold">{title}</text>'

        return f'<svg viewBox="0 0 {width} {height}" xmlns="http://www.w3.org/2000/svg">\n{title_svg}\n' + '\n'.join(parts) + '\n</svg>'


if __name__ == '__main__':
    dg = DiagramGenerator()
    with open('/tmp/test_mesh.svg', 'w') as f:
        f.write(dg.mesh_topology(5))
    with open('/tmp/test_star.svg', 'w') as f:
        f.write(dg.star_topology(6, "Switch"))
    with open('/tmp/test_tcp.svg', 'w') as f:
        f.write(dg.tcp_ip_stack())
    print("SVGs generated in /tmp/")
