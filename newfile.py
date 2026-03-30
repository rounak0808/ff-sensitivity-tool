print("🔥 Free Fire Sensitivity Optimizer 🔥")

dpi = int(input("Enter your DPI (e.g. 300, 600): "))
playstyle = input("Enter playstyle (aggressive/balanced/sniper): ").lower()

if dpi < 300:
    base = 80
elif dpi < 600:
    base = 60
else:
    base = 40

if playstyle == "aggressive":
    sensitivity = base + 10
elif playstyle == "sniper":
    sensitivity = base - 10
else:
    sensitivity = base

print("\n✅ Recommended Sensitivity:")
print(f"General: {sensitivity}")
print(f"Red Dot: {sensitivity + 5}")
print(f"2x Scope: {sensitivity - 5}")
print(f"4x Scope: {sensitivity - 10}")