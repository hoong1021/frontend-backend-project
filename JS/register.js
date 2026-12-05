const API_BASE_URL = 'http://127.0.0.1:8000'

async function register() {
  const username = document.querySelector('.username')
  const nickname = document.querySelector('.nickname')
  const email = document.querySelector('.email')
  const password = document.querySelector('.password')
  const obj = {
    username: username.value,
    nickname: nickname.value,
    email: email.value,
    password: password.value,
  }

  try {
    const response = await fetch(`${API_BASE_URL}/register`, {
      method: 'post',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify(obj)

    })

    if (response.ok) {
      location.href = '../HTML/login.html'
    } else if (response.status === 400) {
      alert('Username already exist')
    }
  } catch (err) {
    console.log(err)

  }
}


const password = document.querySelector('.password')
const confirmPassword = document.querySelector('.confirm')
const submit = document.querySelector('.submit')
submit.addEventListener('click', (e) => {
  e.preventDefault()
  if (password.value !== confirmPassword.value) {
    alert('Incorrect Password')
  } else {
    register()
  }
})
