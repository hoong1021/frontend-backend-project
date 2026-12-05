const API_BASE_URL = 'http://127.0.0.1:8000'

async function login(username, password) {
  const form = new FormData()

  form.append('username', username)
  form.append('password', password)

  try {
    const response = await fetch(`${API_BASE_URL}/token`, {
      method: 'post',
      body: form
    })

    if (!response.ok) {
      const error = await response.json()
      throw new Error(error.detail)
    }
    
    const accessToken = await response.json()
    console.log(accessToken)
    
    localStorage.setItem('accessToken', JSON.stringify(accessToken))
    location.href = '../HTML/home.html'

  } catch (err) {
    alert(err)
  }
}

document.addEventListener('DOMContentLoaded', () => {
  const submit = document.querySelector('form')
  submit.addEventListener('submit', (e) => {
    e.preventDefault()
    const username = document.querySelector('.username')
    const password = document.querySelector('.password')
    login(username.value, password.value.trim())
  })
})











