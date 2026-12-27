"""The home page's opening film: python _src/opening.py <folder with the trailer shots>   -> assets/film/opening.mp4 + .webp"""
import subprocess, sys
T = sys.argv[1]; L, X = 3.6, .7
S = [("shots310/x_gallop", 2.2), ("shots300/w_nave", 1.8), ("shots310/x_powder", 2.2), ("shots310/choir_patrol", 1.5), ("shots310/v8_yard", 1.5), ("shots310/evo3", 1.8), ("shots300/n9_coach", 4.6)]
S.append((S[0][0], S[0][1])); a = []; f = []
for i, (n, s) in enumerate(S):
    a += ["-ss", str(s), "-t", str(L if i < len(S) - 1 else X + .1), "-i", f"{T}/{n}.avi"]
    f.append(f"[{i}:v]scale=1600:900:flags=lanczos,fps=30,format=yuv420p,setpts=PTS-STARTPTS,settb=1/30[v{i}]")
p = "v0"
for i in range(1, len(S)):
    f.append(f"[{p}][v{i}]xfade=transition=fade:duration={X}:offset={i * (L - X):.2f}[x{i}]"); p = f"x{i}"
end = (len(S) - 1) * (L - X) + X
f.append(f"[{p}]trim={X}:{end},setpts=PTS-STARTPTS[o]")
subprocess.run(["ffmpeg", "-y", "-v", "error", *a, "-filter_complex", ";".join(f), "-map", "[o]", "-an", "-c:v", "libx264", "-crf", "28", "-preset", "slow", "-pix_fmt", "yuv420p", "-movflags", "+faststart", "assets/film/opening.mp4"], check=True)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", "assets/film/opening.mp4", "-frames:v", "1", "-quality", "82", "assets/film/opening.webp"], check=True)
