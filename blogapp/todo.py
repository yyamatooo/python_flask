from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from .auth.routes import login_required
from .models import Todo
from . import db

todo_bp = Blueprint('todo', __name__)

@todo_bp.route('/todos')
@login_required
def todo_list():
    tasks = Todo.query.filter_by(user_id=session['user_id']).all()
    return render_template('todo/list.html', tasks=tasks)

@todo_bp.route('/todos/new', methods=['POST'])
@login_required
def add_task():
    content = request.form['content']
    if content: 
        new_task = Todo(content=content, user_id=session['user_id'])
        db.session.add(new_task)
        db.session.commit()
        return redirect(url_for('todo.todo_list'))

@todo_bp.route('/todos/<int:task_id>/toggle', methods=['POST'])
@login_required
def update_task(task_id):
    task = Todo.query.get_or_404(task_id)
    if task.user_id != session['user_id']:
        return redirect(url_for('todo.todo_list'))
        
    task.is_done = not task.is_done
    db.session.commit()
    return redirect(url_for('todo.todo_list'))

@todo_bp.route('/todos/<int:task_id>/delete', methods=['POST'])
@login_required
def delete_task(task_id):
    task = Todo.query.get_or_404(task_id)
    if task.user_id != session['user_id']:
        return redirect(url_for('todo.todo_list'))
    db.session.delete(task)
    db.session.commit()
    return redirect(url_for('todo.todo_list'))