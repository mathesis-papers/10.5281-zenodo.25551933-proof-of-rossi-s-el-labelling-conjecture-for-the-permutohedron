Proof of Rossi's EL-labelling conjecture for the permutohedron
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

Build the note with Tectonic 0.17.0 using tectonic note.tex or run
pdflatex note.tex twice. The bibliography and table are in note.tex.

Run python3 check.py with Python 3.9 or later, keeping pairs.txt beside it.
No packages are needed. Each block is a string of its digits in increasing
order. In pairs.txt each line gives a strict label followed by all ordered
pairs of blocks receiving it. The weak label for each pair is one less.
The labels from the empty face are inversion numbers for both conventions.

The cut rule of Theorem 1 has a general proof in Sections 2 and 3.
The program checks it separately for two through six letters. For the
upper bound in Corollary 4 the four-letter table is checked exhaustively.
Each saturated path contributes a separate row to its endpoint group.
The program checks the alphabets, unique rising row, agreement between
the two conventions and strict lexicographic comparison with every other
row. The final columns count closed intervals and paths across them.

rule n faces intervals paths
cut 2 4 9 10
cut 3 14 51 74
cut 4 76 441 978
cut 5 542 5043 20252
cut 6 4684 71289 614226
pair 4 76 441 978
length intervals paths
0 76 76
1 182 182
2 144 288
3 38 288
4 1 144
