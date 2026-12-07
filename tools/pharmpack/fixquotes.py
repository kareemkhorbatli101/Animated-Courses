import io, sys, re
p = sys.argv[1]
s = io.open(p, encoding="utf-8").read()
# escaped inner double quotes -> curly pair, alternating
out, open_q = [], True
i = 0
while i < len(s):
    if s[i] == "\\" and i + 1 < len(s) and s[i+1] == '"':
        out.append("“" if open_q else "”"); open_q = not open_q; i += 2
    else:
        out.append(s[i]); i += 1
s = "".join(out)
s = s.replace("'", "’")          # apostrophes (all literals are double-quoted)
s = s.replace(" - ", " — ")      # spaced hyphen -> em dash
io.open(p, "w", encoding="utf-8").write(s)
print("fixed", p)
