import os
from app.forms.comment_form import CommentForm
from app.models.comment import Comment
from flask import Blueprint, render_template, redirect, url_for, flash, current_app
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
from flask import abort
from app import db
from app.forms.post_form import PostForm
from app.models.post import Post
from flask import request
blog = Blueprint("blog", __name__)


@blog.route("/")
def home():

    search = request.args.get("search")

    if search:
        posts = Post.query.filter(
            Post.title.contains(search)
        ).order_by(Post.created_at.desc()).all()
    else:
        posts = Post.query.order_by(Post.created_at.desc()).all()

    return render_template(
        "index.html",
        posts=posts
    )


@blog.route("/create", methods=["GET", "POST"])
@login_required
def create_post():

    form = PostForm()

    if form.validate_on_submit():

        filename = None

        if form.image.data:

            image = form.image.data

            filename = secure_filename(image.filename)

            image.save(
                os.path.join(
                    current_app.root_path,
                    "static",
                    "uploads",
                    filename
                )
            )

        post = Post(
            title=form.title.data,
            content=form.content.data,
            image=filename,
            user_id=current_user.id
        )

        db.session.add(post)
        db.session.commit()

        flash("Post created successfully!", "success")

        return redirect(url_for("blog.home"))

    return render_template(
    "create_post.html",
    form=form,
    edit=False
)
@blog.route("/post/<int:post_id>", methods=["GET", "POST"])
def view_post(post_id):

    post = Post.query.get_or_404(post_id)

    form = CommentForm()

    if current_user.is_authenticated and form.validate_on_submit():

        comment = Comment(
            content=form.content.data,
            user_id=current_user.id,
            post_id=post.id
        )

        db.session.add(comment)
        db.session.commit()

        flash("Comment added successfully!", "success")

        return redirect(url_for("blog.view_post", post_id=post.id))

    return render_template(
        "view_post.html",
        post=post,
        form=form
    )
@blog.route("/edit/<int:post_id>", methods=["GET", "POST"])
@login_required
def edit_post(post_id):

    post = Post.query.get_or_404(post_id)

    if post.user_id != current_user.id:
        abort(403)

    form = PostForm()

    if form.validate_on_submit():

        post.title = form.title.data
        post.content = form.content.data

        if form.image.data:

            image = form.image.data
            filename = secure_filename(image.filename)

            image.save(
                os.path.join(
                    current_app.root_path,
                    "static",
                    "uploads",
                    filename
                )
            )

            post.image = filename

        db.session.commit()

        flash("Post updated successfully!", "success")

        return redirect(url_for("blog.view_post", post_id=post.id))

    # Pre-fill the form when opening the page
    form.title.data = post.title
    form.content.data = post.content

    return render_template(
    "create_post.html",
    form=form,
    edit=False
)
@blog.route("/delete/<int:post_id>")
@login_required
def delete_post(post_id):

    post = Post.query.get_or_404(post_id)

    if post.user_id != current_user.id:
        abort(403)

    db.session.delete(post)
    db.session.commit()

    flash("Post deleted successfully!", "success")

    return redirect(url_for("blog.home"))
@blog.route("/my-posts")
@login_required
def my_posts():

    posts = Post.query.filter_by(
        user_id=current_user.id
    ).order_by(
        Post.created_at.desc()
    ).all()

    return render_template(
        "my_posts.html",
        posts=posts
    )
@blog.route("/comment/delete/<int:comment_id>")
@login_required
def delete_comment(comment_id):

    comment = Comment.query.get_or_404(comment_id)

    if comment.user_id != current_user.id:
        abort(403)

    post_id = comment.post_id

    db.session.delete(comment)
    db.session.commit()

    flash("Comment deleted.", "success")

    return redirect(url_for("blog.view_post", post_id=post_id))