from flask import Flask ,redirect,render_template
app = Flask(__name__)


#8 html pages, 12routes


@app.route('/')
def base():
    return redirect('login')

@app.route('/login',methods=['GET','POST'])
def login():
    return render_template('login.html')


@app.route('/register',methods=['GET','POST'])
def register():
    return render_template('register.html') 


@app.route('/forgotpassword',methods=['GET','POST'])
def forgotpassword():
    return render_template('forgotpassword.html')


@app.route('/resetpassword',methods=['GET','POST'])
def resetpassword():
    return render_template('resetpassword.html')



@app.route('/dashboard/<username>')
def dashboard():
    #view notes
    return render_template('dashboard.html')



@app.route('/createnote',methods=['POST'])
def createnote():
    return render_template('/dashboard')



@app.route('/editnote/<int:note_id>',methods=['GET','POST'])
def editnote():
    return render_template('editnote.html')


@app.route('/deletenote/<int:note_id>',methods=['POST'])
def deletenote():
    return render_template('/dashboard')



@app.route('/profile/<username>')
def profile():
    return render_template('profile.html')


@app.route('/logout',methods=['GET','POST'])
def logout():
    return render_template('login')


if __name__ == "__main__":
    app.run(debug=True)










