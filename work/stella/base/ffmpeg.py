"""O FFMPEG DA CASA: quem mexe em som ou em vídeo o pede aqui: a voz, o ouvido, a visão, o gesto e o relatório do Argus. Morava no mundo fixo do Argus (motor/mundo)."""


def ffmpeg():
    """→ o programa: o da máquina, se houver, senão o que vem no pacote imageio-ffmpeg (sem precisar instalar no sistema)."""
    import shutil
    if shutil.which('ffmpeg'): return 'ffmpeg'
    try:
        import imageio_ffmpeg; return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception: return 'ffmpeg'
