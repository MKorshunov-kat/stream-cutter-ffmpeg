import subprocess
import sys
import os

def cut_stream(input_file, output_file="output_vertical.mp4"):
    """
    Автоматическая нарезка и компоновка стрима под вертикальный формат 1080x1920.
    Использует filter_complex для обрезки (crop) и вертикального стека (vstack).
    """
    if not os.path.exists(input_file):
        print(f"Ошибка: файл {input_file} не найден.")
        return

    filter_complex = (
        "[0:v]crop=w=640:h=360:x=1280:y=0,scale=1080:960[webcam];"
        "[0:v]crop=w=1080:h=960:x=420:y=120,scale=1080:960[game];"
        "[webcam][game]vstack=inputs=2[v]"
    )

    cmd = [
        "ffmpeg",
        "-i", input_file,
        "-filter_complex", filter_complex,
        "-map", "[v]",
        "-map", "0:a?",
        "-c:v", "libx264",
        "-preset", "fast",
        "-crf", "23",
        "-c:a", "aac",
        "-b:a", "192k",
        output_file
    ]

    print(f"Запуск обработки видео: {input_file} -> {output_file}")
    print("Команда FFmpeg:", " ".join(cmd))
    
    try:
        subprocess.run(cmd, check=True)
        print(f"Готово! Файл сохранен как {output_file}")
    except subprocess.CalledProcessError as e:
        print(f"Ошибка при выполнении FFmpeg: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Использование: python cutter.py <путь_к_видео.mp4>")
    else:
        cut_stream(sys.argv[1])
