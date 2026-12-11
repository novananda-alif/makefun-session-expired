line = 'Your session expired, so the form kept your keystrokes, your hope, and absolutely none of the data.'
print(line, end="")
import os; os.makedirs('/output', exist_ok=True); open('/output/entry.txt','w').write(line)

