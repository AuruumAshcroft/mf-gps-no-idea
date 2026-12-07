import os

out = os.path.join(os.environ.get('MAKEFUN_OUTPUT_DIR', '/output'), 'entry.txt')
os.makedirs(os.path.dirname(out), exist_ok=True)
with open(out, 'w', encoding='utf-8') as f:
    f.write("You have arrived at your destination: a cornfield. Honestly, I stopped knowing where we were about six turns ago.")
print(out)
