from flask import Flask,redirect,url_for,render_template,request
from mysql import mysql,register,auther
app = Flask(__name__)


@app.route('/')
def welcome():
    return render_template('index.html')

@app.route('/submit',methods=['POST','GET'])
def submit():
        
        result = mysql(request.form['user_name'],request.form['pwd'])
        if result :  
            user_name_val =request.form['user_name']
            otp = auther(user_name_val)
            return render_template('2_step.html',user=user_name_val,otp=otp)
        else:
            return render_template('index.html')


@app.route('/register',methods=['POST','GET'])
def register_redirect():
        return render_template('register.html')

@app.route('/register_Done',methods=['POST','GET'])
def register_page():
        result = register(request.form['user_name'],request.form['pwd'],request.form['email'])
        if result :
            return render_template('index.html')
        else:
            return render_template('register.html')
        
        
@app.route('/check',methods=['POST','GET'])
def check():
    test = ''.join(list(request.form["n1"]+request.form["n2"]+request.form["n3"]+request.form["n4"]+request.form["n5"]+request.form["n6"])) 
    otp = request.form['otp']
    user = request.form['user']
    #If you don't print this you will get the error of "Index out of bounds" and you get Data base
    print(otp)
    if test == otp:
        return render_template('3_step.html',rel=user)
    user_name_val = user
    otp = auther(user_name_val)
    return render_template("2_step.html",val="Re-Enter" , user = user_name_val , otp = otp)


@app.route('/home',methods=['POST','GET'])
def home():
    return render_template('home.html')


if __name__ == "__main__":
      app.run(debug=True)   
    

   
   
   
   
   
   
   
   
   
   
   
   
   



   
   
    
#@app.route('/check',methods=['POST','GET'])
#def check():
 #   test = ''.join(list(request.form["n1"]+request.form["n2"]+request.form["n3"]+request.form["n4"]+request.form["n5"]+request.form["n6"])) 
 #   otp = request.form['otp']
 #   user = request.form['user']
 #   if test == otp:
 #       return render_template('home.html',rel=user)
  #  return render_template("2_step.html",val="re-enter")
#if __name__ == "__main__":
