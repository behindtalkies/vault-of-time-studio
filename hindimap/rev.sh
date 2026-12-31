cd $1; ffmpeg -nostdin -i $2.mp4 -af ebur128=peak=true -vf blackdetect=d=0.1 -f null - 2>&1 | grep -E "black_start|I: |Peak:" | tail -2
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $2.mp4); B=$(python3 -c "print(int(1780*8/$D-42))")
ffmpeg -nostdin -y -v error -i $2.mp4 -vf "fps=24,scale=432:-2" -c:v libx264 -preset slow -b:v ${B}k -pass 1 -an -f null /dev/null; ffmpeg -nostdin -y -v error -i $2.mp4 -vf "fps=24,scale=432:-2" -c:v libx264 -preset slow -b:v ${B}k -pass 2 -c:a aac -b:a 40k -ac 1 -movflags +faststart rev.mp4; ls -la rev.mp4
ffmpeg -nostdin -y -v error -i $2.mp4 -vf "fps=1/2.2,scale=216:-1,tile=10x3" -frames:v 1 sheet.jpg
