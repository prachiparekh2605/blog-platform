from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, FileField, SubmitField
from wtforms.validators import DataRequired, Length


class PostForm(FlaskForm):

    title = StringField(
        "Title",
        validators=[
            DataRequired(),
            Length(max=200)
        ]
    )

    content = TextAreaField(
        "Content",
        validators=[
            DataRequired()
        ]
    )

    image = FileField("Featured Image")

    submit = SubmitField("Publish")