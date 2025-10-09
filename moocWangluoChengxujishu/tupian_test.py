import flask
app=flask.Flask("web",static_folder="static")


@app.route("/")
def index():
    html="<h1>Image</h><img src='/Users/linzhiying/xiaoyupractice/moocWangluoChengxujishu/static/0825practice.jpg'>"
    return html

app.debug=True
app.run()

