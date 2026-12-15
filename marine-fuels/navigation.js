// Only the site menus are needed here. Enquiries go directly to email.
(() => {
  const menus = [
    [document.querySelector('#menu'), document.querySelector('#nav')],
    [document.querySelector('.opener'), document.querySelector('.group')]
  ]
  function closeAll(restoreFocus = false) {
    for (const [button, menu] of menus) {
      if (menu.classList.contains('open')) {
        menu.classList.remove('open')
        button.setAttribute('aria-expanded', 'false')
        if (restoreFocus) button.focus()
      }
    }
  }
  for (const [button, menu] of menus) {
    button.addEventListener('click', event => {
      event.stopPropagation()
      const open = !menu.classList.contains('open')
      closeAll()
      if (open) {
        menu.classList.add('open')
        button.setAttribute('aria-expanded', 'true')
      }
    })
  }
  document.addEventListener('click', () => closeAll())
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape') closeAll(true)
  })
})()
