from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired, Length, Email


class CodeForm(FlaskForm):
    code = StringField('Enter ICD or CPT Code', validators=[DataRequired(), Length(min=3, max=10)])
    submit = SubmitField('Validate Code')


class EmailForm(FlaskForm):
    email = StringField('Send Result To Email', validators=[DataRequired(), Email()])
    send = SubmitField('Send Email')
