from flask import Flask,render_template,url_for,request,redirect
import random
app = Flask(__name__)
ToDos = [{
    'id': 1,
    'name': 'Write SQL',
    'checked': False,
},{
    'id': 2,
    'name': 'Write Python',
    'checked': True,
}]
@app.route("/", methods = ["GET"] )
@app.route("/home", methods = ["GET"])
def home():
    return render_template("base.html", items=ToDos)
@app.route("/add", methods = ["POST"])
def add():
        
    todo_name = request.form['input_flask']
    cur_id = random.randint(1,1000)
    ToDos.append({
        'id': cur_id,
        'name': todo_name,
        'checked' : False
    })
    return redirect(url_for("home"))
@app.route("/mark/<int:todo_id>", methods=["POST"])
def mark_todo(todo_id):
    for todo in ToDos:
        if todo['id'] == todo_id:
            todo['checked'] = not todo['checked']
            break
    return redirect(url_for("home"))
@app.route("/delete/<int:todo_id>", methods=["POST"])
def delete_todo(todo_id):
    global ToDos
    for todo in ToDos:
        if todo['id'] == todo_id:
            ToDos.remove(todo)
    return redirect(url_for("home"))
if __name__ == "__main__":
    app.run(debug=True)