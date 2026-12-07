const API_BASE_URL = 'http://127.0.0.1:8000'

async function render({ access_token, }) {
  try {
    const response = await fetch(`${API_BASE_URL}/user/me`, {
      method: 'get',
      headers: {
        'Authorization': `Bearer ${access_token}`
      }
    })

    if (!response.ok) {
      location.href = '../HTML/login.html'
      alert('Token expired, please login again')

    }

    const user = await response.json()
    document.querySelector('.username').textContent = user.username
    document.querySelector('.email').textContent = user.email

  } catch (err) {
    console.log(err)
  }
}

async function getTask({ access_token, }) {
  try {
    const response = await fetch(`${API_BASE_URL}/task/me`, {
      method: 'get',
      headers: {
        'Authorization': `Bearer ${access_token}`
      }
    })

    task = await response.json()
    for (let i = 0; i < task.length; i++) {
      createTask(task[i].title, task[i].description)
    }

  } catch (err) {
    console.log(err)
  }

}

async function saveTask(task, { access_token, }) {
  try {
    const response = await fetch(`${API_BASE_URL}/task/save`, {
      method: 'post',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${access_token}`
      },
      body: JSON.stringify(task)
    })

    if (!response.ok) {
      alert('An anomaly has been detected, please try again')
      throw new Error('Fail to save')
    }

  } catch (err) {
    console.log(err)
  }
}

async function editTask({ access_token, }) {
  try {
    const response = await fetch(`${API_BASE_URL}/task/edit${taskID}`, {
      method: 'put',
      headers: {
        'Authorization': `Bearer ${access_token}`
      }
    })
  } catch (err) {
    console.log(err)
  }
}

const accessToken = JSON.parse(localStorage.getItem('accessToken'))
if (!accessToken) {
  location.href = '../HTML/login.html'
  alert('Please login again')
  throw new Error('Token Not Found')
}

render(accessToken)
getTask(accessToken)




// dashboard 
const menu = document.querySelector('.menu')
menu.addEventListener('click', (e) => {
  if (e.target.tagName === 'A') {
    document.querySelector('.menu li a.active').classList.remove('active')
    e.target.classList.add('active')
  }
})


const modal = document.querySelector('.modal-overlay')
const taskTitle = document.querySelector('.task-title')
const taskDescription = document.querySelector('.task-description')


function createTask(title, description) {

  const taskList = document.querySelector('.task-list')

  const card = document.createElement('div')
  card.classList.add('task-card')

  const cardHeader = document.createElement('div')
  cardHeader.classList.add('task-card-header')

  const taskTitle = document.createElement('h4')
  taskTitle.textContent = title

  const cardAction = document.createElement('div')
  cardAction.classList.add('task-actions')

  const editBtn = document.createElement('button')
  editBtn.classList.add('edit-btn')
  editBtn.textContent = 'Edit'

  const deleteBtn = document.createElement('button')
  deleteBtn.classList.add('del-btn')
  deleteBtn.textContent = 'Del'

  const taskDescription = document.createElement('p')
  taskDescription.textContent = description



  cardAction.appendChild(editBtn)
  cardAction.appendChild(deleteBtn)

  cardHeader.appendChild(taskTitle)
  cardHeader.appendChild(cardAction)

  card.appendChild(cardHeader)
  card.appendChild(taskDescription)

  taskList.appendChild(card)
}



//add task button
const addButton = document.querySelector('.add-btn')
addButton.addEventListener('click', () => {
  modal.classList.add('show')
  setTimeout(() => {
    taskTitle.focus()
  }, 10)
})

//cancel button
const cancelButton = document.querySelector('.cancel-btn')
cancelButton.addEventListener('click', () => {
  modal.classList.remove('show')

  //make the textarea blank when cancel
  taskTitle.value = ''
  taskDescription.value = ''
})


//save button
const saveButton = document.querySelector('.save-btn')
saveButton.addEventListener('click', () => {
  if (!taskTitle.value) {
    alert('Please enter task title')
    return
  }

  const task = {
    title: taskTitle.value,
    description: taskDescription.value
  }

  saveTask(task, accessToken)

  modal.classList.remove('show')
  createTask(taskTitle.value, taskDescription.value)


  taskTitle.value = ''
  taskDescription.value = ''

})





