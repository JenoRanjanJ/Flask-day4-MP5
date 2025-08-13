from flask import Flask, render_template, redirect, url_for, flash
from forms import BugReportForm, SEVERITY_CHOICES

app = Flask(__name__)
app.config["SECRET_KEY"] = "change-this-key"

@app.route("/", methods=["GET", "POST"])
def bug_report():
    form = BugReportForm()
    if form.validate_on_submit():
        severity_value = form.severity.data
        if severity_value == "low":
            flash("Bug reported successfully. We will look into it soon.", "success")
        elif severity_value == "medium":
            flash("Bug reported. It will be addressed with priority.", "warning")
        elif severity_value == "high":
            flash("Critical bug reported! Our team is on it immediately.", "danger")
        return redirect(url_for("bug_report"))
    return render_template("bug_report.html", form=form)

if __name__ == "__main__":
    app.run(debug=False)
