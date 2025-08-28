let typingTimer
const doneTypingInterval = 500

const searchInput = document.getElementById('search')
if (searchInput.value !== '') {
  const endPosition = searchInput.value.length
  searchInput.setSelectionRange(endPosition, endPosition)
}

searchInput.addEventListener('keyup', () => {
  clearTimeout(typingTimer)
  typingTimer = setTimeout(doneTyping, doneTypingInterval)
})

function doneTyping() {
  // Hint: ใช้ template tag 'url' แทน '/'
  const faculty = searchInput.dataset.url
  window.location.href = `${faculty}?search=${searchInput.value}`
}
if (searchInput.value) searchInput.focus()