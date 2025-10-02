from flask import Flask, request, render_template_string

app = Flask(__name__)
html = '''
<h1>What is your Username</h1>
<form method="POST">
  <input type="text" name="Username">
  <button type="submit">Submit</button>
</form>
'''

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        Username = request.form['Username']
        print(Username)
        return f'You submitted: {Username}'
    return render_template_string(html)
    



if __name__ == '__main__':
    app.run(debug=True)
