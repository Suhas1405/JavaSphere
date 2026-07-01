from flask import Flask, render_template

app = Flask(__name__)

# Home
@app.route('/')
def home():
    return render_template('home.html')

# About Java
@app.route('/what-is-java')
def what_is_java():
    return render_template('what-is-java.html')

# History
@app.route('/history')
def history():
    return render_template('history.html')

# Architecture
@app.route('/architecture')
def architecture():
    return render_template('architecture.html')

# Applications
@app.route('/applications')
def applications():
    return render_template('applications.html')

# Fundamentals
@app.route('/fundamentals')
def fundamentals():
    return render_template('fundamental.html')

# OOP Concepts
@app.route('/oop_concepts')
def oop_concepts():
    return render_template('oop_concepts.html')

# Advanced Java
@app.route('/advanced-java')
def advanced_java():
    return render_template('advance-java.html')

# Frameworks
@app.route('/frameworks')
def frameworks():
    return render_template('frameworks.html')

# Roadmap
@app.route('/roadmap')
def roadmap():
    return render_template('roadmap.html')

@app.route('/resources')
def resources():
    return render_template('resources.html')


if __name__ == "__main__":
    app.run(debug=True)