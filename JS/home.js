const API_BASE_URL = 'http://127.0.0.1:8000'

let currentUser = null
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
    currentUser = user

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


async function saveTask(task, { access_token, }) {
  try {
    const response = await fetch(`${API_BASE_URL}/save`, {
      method: 'post',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${access_token}`
      },
      body: JSON.stringify(task)
    })
    
  } catch (err) {
    console.log(err)
  }
}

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
  modal.classList.remove('show')

  const taskList = document.querySelector('.task-list')

  const card = document.createElement('div')
  card.classList.add('task-card')

  const title = document.createElement('h4')
  title.textContent = taskTitle.value

  const description = document.createElement('p')
  description.textContent = taskDescription.value

  card.appendChild(title)
  card.appendChild(description)

  taskList.appendChild(card)

  const task = {
    username: currentUser.username,
    title: taskTitle.value,
    description: taskDescription.value
  }

  taskTitle.value = ''
  taskDescription.value = ''

  console.log(accessToken)
  saveTask(task, accessToken)
})



