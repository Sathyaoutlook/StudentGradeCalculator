from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = 'your_grade_secret_key'

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        try:
            
            grade1 = float(request.form.get('grade1', 0))
            grade2 = float(request.form.get('grade2', 0))
            grade3 = float(request.form.get('grade3', 0))
            grade4 = float(request.form.get('grade4', 0))
            grade5 = float(request.form.get('grade5', 0))

            grades = [grade1, grade2, grade3, grade4, grade5]

            # Basic validation: ensure grades are within a reasonable range
            if not all(0 <= g <= 100 for g in grades):
                flash("Please enter grades between 0 and 100.", 'danger')
                return render_template('home.html', grade1=grade1, grade2=grade2, grade3=grade3, grade4=grade4, grade5=grade5)

            # Calculate average
            total_grades = sum(grades)
            num_grades = len(grades)
            average = total_grades / num_grades

            # Redirect to results page, passing average as a query parameter
            return redirect(url_for('show_result', average=average))

        except ValueError:
            flash("Invalid input. Please enter numerical values for grades.", 'danger')
            return render_template('home.html')
        except Exception as e:
            flash(f"An unexpected error occurred: {e}", 'danger')
            return render_template('home.html')

    return render_template('home.html')

@app.route('/result')
def show_result():
    average = request.args.get('average', type=float)
    
    if average is None:
        flash("No grade average provided.", 'warning')
        return redirect(url_for('home'))

    letter_grade = ""
    if average >= 90:
        letter_grade = "A"
    elif average >= 80:
        letter_grade = "B"
    elif average >= 70:
        letter_grade = "C"
    elif average >= 60:
        letter_grade = "D"
    else:
        letter_grade = "F"
        
    return render_template('result.html', average=average, letter_grade=letter_grade)

if __name__ == '__main__':
    app.run(debug=True, port=5010)
