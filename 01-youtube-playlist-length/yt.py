import yt_dlp

PLAYLIST_LINK: str = (
    "https://www.youtube.com/playlist?list=PLAqhIrjkxbuWI23v9cThsA9GvCAUhRvKZ"
)


def convert_seconds(sec):
    hours = sec // 3600
    minutes = (sec % 3600) // 60
    seconds = sec % 60
    return f"{hours} Hours {minutes} Minutes {seconds} Seconds"


def get_playlist_info(yt_link: str):
    ydl_opts = {
        "extract_flat": "in_playlist",
        "quiet": True,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:  # type: ignore
        result = ydl.extract_info(yt_link, download=False)
        total_length = 0

        # for entry in result["entries"]:  # pyright: ignore[reportGeneralTypeIssues]
        #     total_length += entry["duration"]

        for i in range(0, len(result["entries"])):  # type: ignore
            total_length += result["entries"][i]["duration"]  # type: ignore

    return {
        "id": result["id"],
        "title": result["title"],  # type: ignore
        "availability": result["availability"],  # type: ignore
        "length": total_length,  # type: ignore
        "count": len(result["entries"]),  # type: ignore
        "uploader": result["uploader"],  # type: ignore
    }


def sanitize_and_get_info(input_str: str):
    # Preprocessing checks for valid URL

    santized_url = input_str
    info = get_playlist_info(santized_url)
    return info
