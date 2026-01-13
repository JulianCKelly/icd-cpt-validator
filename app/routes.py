from flask import Blueprint, render_template, request, flash, redirect, url_for
from .forms import CodeForm, EmailForm
from utils import lookup_code, send_result_email

main = Blueprint('main', __name__)


@main.route('/', methods=['GET', 'POST'])
def index():
    form = CodeForm()
    email_form = EmailForm()
    result = None

    if form.validate_on_submit():
        code_input = form.code.data.strip()
        result = lookup_code(code_input)

    if email_form.validate_on_submit() and 'result' in request.form:
        email_address = email_form.email.data
        result_data = request.form.get('result')
        send_result_email(email_address, result_data)
        flash('Result emailed successfully!', 'success')
        return redirect(url_for('main.index'))

    return render_template('index.html', form=form, email_form=email_form, result=result)




