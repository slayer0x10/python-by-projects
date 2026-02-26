import yt_dlp

PLAYLIST_LINK: str = (
    "https://www.youtube.com/playlist?list=PLAqhIrjkxbuWI23v9cThsA9GvCAUhRvKZ"
)


def convert_seconds(sec):
    hours = sec // 3600
    minutes = (sec % 3600) // 60
    seconds = sec % 60
    return f"{hours} Hours {minutes} Minutes {seconds} Seconds"


def get_playlist_info(yt_link: str, multiplier: float = 1.0):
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

        print(convert_seconds(total_length))
        print(result.keys())

    return {
        "id": result["id"],
        "title": result["title"],  # type: ignore
        "availability": result["availability"],  # type: ignore
        "length": total_length,  # type: ignore
        "count": len(result["entries"]),  # type: ignore
        "uploader": result["uploader"],  # type: ignore
    }


print(get_playlist_info(PLAYLIST_LINK))
