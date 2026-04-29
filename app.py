from flask import Flask, redirect, render_template, request, url_for

# Comment added foir testing the workflow

import os

app = Flask(__name__)

# In-memory database
items = []

@app.route('/')
def index():
    return render_template('index.html', items=items)

@app.route('/add', methods=['POST'])
def add_item():
    item = request.form.get('item')
    if item:
        items.append(item)
    return redirect(url_for('index'))

def delete_at_index(items_list, index):
    
    if index < len(items_list):
        items_list.pop(index)
    return items_list

@app.route('/delete/<int:index>')
def delete_item(index):
    delete_at_index(items, index)
    return redirect(url_for('index'))

@app.route('/update/<int:index>', methods=['POST'])
def update_item(index):
    if index < len(items):
        items[index] = request.form.get('new_item')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
