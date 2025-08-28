let typingTimer
const doneTypingInterval = 500

const searchInput = document.getElementById('search')
const filterField = document.getElementsByName('a_filter')

if (searchInput.value !== '') {
  const endPosition = searchInput.value.length
  searchInput.setSelectionRange(endPosition, endPosition)
}

searchInput.addEventListener('keyup', () => {
  clearTimeout(typingTimer)
  typingTimer = setTimeout(doneTyping, doneTypingInterval)
})

filterField.forEach((value, index) => {
  value.addEventListener('click', () => {
    doneTyping()
  })
})

function doneTyping() {
  let filterValue = ''
  filterField.forEach((value, index) => {
    filterValue = value.checked ? value.value : filterValue
  })
  // Hint: ใช้ template tag 'url' แทน '/'
  const professor = searchInput.dataset.url
  window.location.href = `${professor}?search=${searchInput.value}&filter=${filterValue}`
}
if (searchInput.value) searchInput.focus()