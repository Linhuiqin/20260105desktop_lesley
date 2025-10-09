import flask
app=flask.Flask("web")

@app.route("/")
def index():
    html="<h1>大家好!</h1>"
    html+="<a href='/eng'>English</a>"
    return html

@app.route("/eng")
def english():
    html="<h1>hello!</h1>"
    html+="<a href='/'>中文</a>"
    return html

app.debug=True
app.run()