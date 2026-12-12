"""main module."""
from flask import Flask, render_template, request
import markdown

# initialize the app
app = Flask(__name__)

@app.route("/")
def home_page():
    return render_template('index.html')


@app.route('/marked-preview', methods=['POST'])
def convert_markdown():

    # NOTE: add error handling accordingly

    payload = request.json
    text_content = payload['content']

    markdown_content = markdown.markdown(text_content)
    response = {'content': markdown_content}
    return response

if __name__ == "__main__":
    app.run()
