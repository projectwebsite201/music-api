import os
from flask import Flask, request, jsonify
from youtube_search import YoutubeSearch
import yt_dlp

app = Flask(__name__)

# සර්වර් එක වැඩද කියලා බලන්න පොඩි Root Route එකක්
@app.route('/')
def home():
    return "Music API is Running Live!"

# 1. සින්දු සර්ච් කරන API එක
@app.route('/search', methods=['GET'])
def search_song():
    query = request.args.get('q')
    if not query:
        return jsonify({"error": "No query provided"}), 400
    
    try:
        # YouTube එකේ සර්ච් කරලා රිසල්ට් 10ක් ගන්නවා
        results = YoutubeSearch(query, max_results=10).to_dict()
        return jsonify(results)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# 2. සින්දුවේ Direct Play Link එක ගන්න API එක
@app.route('/play', methods=['GET'])
def get_audio_url():
    video_id = request.args.get('id')
    if not video_id:
        return jsonify({"error": "No ID provided"}), 400

    # වීඩියෝ ලින්ක් එක නිවැරදිව සෑදීම
    video_url = f"https://www.youtube.com/watch?v={video_id}"
    
    ydl_opts = {
        'format': 'bestaudio/best',
        'quiet': True,
        'noplaylist': True,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(video_url, download=False)
            return jsonify({
                "audio_url": info['url'],
                "title": info.get('title'),
                "thumbnail": info.get('thumbnail')
            })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    # සර්වර් එකෙන් (Render) දෙන Port එක ගන්නවා, නැත්නම් 5000 පාවිච්චි කරනවා
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)