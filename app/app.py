from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <html>
    <head>
        <title>Nginx Reverse Proxy Project</title>
    </head>
    <body style="font-family: Arial; text-align:center; margin-top:80px;">
        <h1>🚀 Nginx Reverse Proxy Project</h1>
        <h2>Developed by Shimya Yusuf</h2>
        <h3>DevOps Portfolio Project</h3>
        <p>This application is running behind an <b>Nginx Reverse Proxy</b> using Docker Compose.</p>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
