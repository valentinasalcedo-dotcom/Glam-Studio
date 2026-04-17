from flask import Flask, render_template, request, redirect, url_for
app=Flask(__name__)
@app.route('/')
def index(): return render_template('index.html')
@app.route('/login', methods=['GET','POST'])
def login():
    if request.method=='POST':
        return redirect(url_for('catalogo'))
    return render_template('login.html')
@app.route('/catalogo')
def catalogo():
    products=[{'name':'Labial','price':'$20'},{'name':'Paleta','price':'$35'},{'name':'Pestañina','price':'$25'}]
    return render_template('catalogo.html', products=products)
if __name__=='__main__': app.run()
