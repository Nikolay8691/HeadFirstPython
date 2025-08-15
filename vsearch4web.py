from flask import Flask, render_template, request, redirect
from markupsafe import escape
from vsearch import search4letters

app = Flask(__name__)

def log_request(req: 'flask_request', res: str) -> None:
	with open('vsearch.log', 'a') as log:
		# print(req.form, file = log, end = '|')
		# print(req.remote_addr, file = log, end = '|')
		# print(req.user_agent, file = log, end = '|')
		# print(res, file = log)

		print(req.form, req.remote_addr, req.user_agent, res, file = log, sep = '|')

		# print(str(dir(req)), res, file = log)

@app.route('/viewlog')
def view_log() -> str:
	with open('vsearch.log') as log:
		contents = log.readlines()
	# return contents
	return escape(contents)

@app.route('/viewlog_table')
def log_table() -> html:
	contents = []
	with open('vsearch.log') as log:
		for line in log:
			contents.append([])
			for item in line.split('|'):
				contents[-1].append(escape(item))
	titles = ('Form_data', 'Remote_addr', 'User_agent', 'Results')
	return render_template('viewlog.html', 
		the_title = 'View Log',
		the_row_titles = titles,
		the_data = contents,)
	# return str(contents)

# @app.route('/')
# def hello() -> str:
# 	return 'Hello world from Flask!'

# @app.route('/')
# def hello() -> '302':
# 	return redirect('/entry')

@app.route('/')
@app.route('/entry')
def entry_page() -> 'html':
	return render_template('entry.html', the_title = "Welcome to search4letters on the web!")

@app.route('/search4', methods = ['POST'])
def do_search() -> 'html':

	phrase = request.form['phrase']
	letters = request.form['letters']
	results = search4letters(phrase, letters)
	print(f'results type is {type(results)}')
	log_request(request, results)
	# return str(search4letters('life, the universe and everything', 'eiru,!'))
	# return str(search4letters(phrase, letters))
	return render_template('results.html', 
		the_title = "Here are your results",
		the_phrase = phrase,
		the_letters = letters,
		the_results = results)

if __name__ == '__main__':
	app.run(debug = True)
