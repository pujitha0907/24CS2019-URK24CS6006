#URK24CS6006
from flask import Flask,render_template,request,redirect
app=Flask (__name__)
students =[
    {"name":"john","regno":"101","cgpa":"8.8"},
    {"name":"anu","regno":"102","cgpa":"7.9"}
    ]
@app.route("/")
def home():
    return render_template ('index.html',students=students)
@app.route("/addstudent",methods=['Post'])
def save():
    student={
        "name":request.form['name'],
        "cgpa":request.form['cgpa'],
        "regno":request.form['regno'],     
    }
    students.append(student)
    return redirect('/')
@app.route("/delete/<student_name>")
def delete(student_name):
    global students
    students=[s for s in students if s['name']!=student_name]
    return redirect("/")
    

if __name__=='__main__':
    app.run(debug=True)
    
