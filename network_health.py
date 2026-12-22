# Offline network health check with sample data
SAMPLES = [
    ("leaf-1", "up", "Established", 12),
    ("leaf-2", "down", "Idle", 0),
    ("spine-1", "up", "Established", 86),

]

def check(link, bgp, utilization):
    issues = []
    if link != "up":
        issues.append("link not up")
    if bgp != "Established":
        issues.append("BGP not established")
    if utilization >= 80:
        issues.append(f"utilization {utilization}%")
    return issues

if __name__ == "__main__":
    for name, link, bgp, utilization in SAMPLES:
        issues = check(link, bgp, utilization)
        print(name + ": " + (", ".join(issues) or "healthy"))
