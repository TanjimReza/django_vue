import { createApp } from 'https://unpkg.com/vue@3/dist/vue.esm-browser.js'

const appElement = document.getElementById('task-app')
const initialTasksElement = document.getElementById('initial-tasks')

if (appElement && initialTasksElement) {
  const initialTasks = JSON.parse(initialTasksElement.textContent)

  createApp({
    data() {
      return {
        tasks: initialTasks,
        newTitle: '',
        error: '',
        action: '',
        actionTaskId: '',
        actionTitle: '',
        actionIsDone: '',
      }
    },
    methods: {
      submitAction() {
        this.$nextTick(() => {
          this.$refs.actionForm.submit()
        })
      },
      setAction(action, { taskId = '', title = '', isDone = '' } = {}) {
        this.action = action
        this.actionTaskId = taskId
        this.actionTitle = title
        if (typeof isDone === 'boolean') {
          this.actionIsDone = String(isDone)
        } else {
          this.actionIsDone = ''
        }
        this.submitAction()
      },
      createTask() {
        if (!this.newTitle) {
          this.error = 'Please enter a task title.'
          return
        }
        this.error = ''
        this.setAction('create', { title: this.newTitle })
      },
      toggleTask(task) {
        this.setAction('toggle', { taskId: task.id, isDone: task.is_done })
      },
      editTask(task) {
        const title = window.prompt('Update task title', task.title)
        if (title === null) {
          return
        }
        const trimmed = title.trim()
        if (!trimmed) {
          this.error = 'Title cannot be empty.'
          return
        }
        this.error = ''
        this.setAction('edit', { taskId: task.id, title: trimmed })
      },
      deleteTask(task) {
        if (!window.confirm('Delete this task?')) {
          return
        }
        this.error = ''
        this.setAction('delete', { taskId: task.id })
      },
    },
  }).mount('#task-app')
}
