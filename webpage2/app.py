from flask import Flask, render_template, request, redirect, url_for, session, flash

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'

# This dictionary acts as our user database.
users = {'admin': 'password'}

@app.route('/')
def home():
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username in users and users[username] == password:
            session['logged_in'] = True
            session['username'] = username
            flash('Login successful!')
            return redirect(url_for('success'))
        else:
            flash('Invalid username or password. Please try again.')
    return render_template('login.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username in users:
            flash('Username already exists. Please choose a different one.')
            return redirect(url_for('signup'))
        else:
            users[username] = password
            flash('Registration successful! You can now log in.')
            return redirect(url_for('login'))
    return render_template('signup.html')

@app.route('/success')
def success():
    if not session.get('logged_in'):
        flash('Please log in to access this page.')
        return redirect(url_for('login'))
    return f'<h1>Hello, {session.get("username")}! You are logged in successfully.</h1>'

@app.route('/admin')
def admin():
    # Step 1: Check if a user is logged in
    if not session.get('logged_in'):
        flash('You must be logged in to view this page.')
        return redirect(url_for('login'))

    # Step 2: Check if the logged-in user is the admin
    if session.get('username') != 'admin':
        flash('You do not have permission to view this page.')
        return redirect(url_for('success'))  # Or redirect them to a different page

    # If both checks pass, render the admin page
    logged_in_user = session.get('username', 'No one')
    return render_template('admin.html', users=users, logged_in_user=logged_in_user)

@app.route('/logout')
def logout():
    session.pop('logged_in', None)
    session.pop('username', None)
    flash('You have been logged out.')
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)