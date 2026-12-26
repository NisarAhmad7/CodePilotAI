// app.js - Task management logic for Colorful Todo
// DOM element references
const taskForm = document.getElementById('task-input-form');
const newTaskInput = document.getElementById('new-task');
const taskList = document.getElementById('tasks');
const filterContainer = document.getElementById('filters');
const filterButtons = filterContainer ? filterContainer.querySelectorAll('button[data-filter]') : [];
const taskTemplate = document.getElementById('task-template');

let tasks = [];
let currentFilter = 'all'; // all | active | completed

/** Load tasks from localStorage and render */
function loadTasks() {
  const stored = localStorage.getItem('tasks');
  try {
    tasks = stored ? JSON.parse(stored) : [];
  } catch (e) {
    console.error('Failed to parse stored tasks:', e);
    tasks = [];
  }
  renderTasks(currentFilter);
}

function saveTasks() {
  localStorage.setItem('tasks', JSON.stringify(tasks));
}

function renderTasks(filter = 'all') {
  // Clear list
  taskList.innerHTML = '';
  const filtered = tasks.filter(t => {
    if (filter === 'active') return !t.completed;
    if (filter === 'completed') return t.completed;
    return true;
  });
  filtered.forEach(task => {
    const clone = taskTemplate.content.cloneNode(true);
    const li = clone.querySelector('li');
    li.dataset.taskId = task.id;
    // Checkbox
    const checkbox = li.querySelector('input[type="checkbox"]');
    checkbox.checked = task.completed;
    checkbox.addEventListener('change', () => toggleComplete(task.id));
    // Label
    const label = li.querySelector('label');
    label.textContent = task.text;
    if (task.completed) label.classList.add('completed');
    // Edit button
    const editBtn = li.querySelector('.edit-btn');
    editBtn.addEventListener('click', () => editTask(task.id));
    // Delete button
    const delBtn = li.querySelector('.delete-btn');
    delBtn.addEventListener('click', () => deleteTask(task.id));
    // Append
    taskList.appendChild(li);
  });
}

function addTask(event) {
  event.preventDefault();
  const text = newTaskInput.value.trim();
  if (!text) return;
  const newTask = { id: Date.now(), text, completed: false };
  tasks.push(newTask);
  saveTasks();
  renderTasks(currentFilter);
  newTaskInput.value = '';
}

function toggleComplete(id) {
  const task = tasks.find(t => t.id === id);
  if (!task) return;
  task.completed = !task.completed;
  saveTasks();
  renderTasks(currentFilter);
}

function deleteTask(id) {
  tasks = tasks.filter(t => t.id !== id);
  saveTasks();
  renderTasks(currentFilter);
}

function editTask(id) {
  const task = tasks.find(t => t.id === id);
  if (!task) return;
  const newText = prompt('Edit task:', task.text);
  if (newText !== null) {
    task.text = newText.trim();
    saveTasks();
    renderTasks(currentFilter);
  }
}

function setFilter(event) {
  const filter = event.target.dataset.filter;
  if (!filter) return;
  currentFilter = filter;
  // Update button ARIA pressed and active class
  filterButtons.forEach(btn => {
    const isActive = btn.dataset.filter === filter;
    btn.setAttribute('aria-pressed', isActive);
    btn.classList.toggle('active-filter', isActive);
  });
  renderTasks(filter);
}

// Attach listeners
if (taskForm) taskForm.addEventListener('submit', addTask);
filterButtons.forEach(btn => btn.addEventListener('click', setFilter));

window.addEventListener('DOMContentLoaded', loadTasks);

// Expose for debugging
window.todoApp = { loadTasks, addTask, toggleComplete, deleteTask, editTask, setFilter, renderTasks };
