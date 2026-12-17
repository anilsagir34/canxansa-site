// Language menu on the inner pages: close on outside click, Escape or when focus leaves.
(() => {
  const menu = document.querySelector('.lang-menu')
  if (!menu) return
  const close = () => { menu.open = false }
  document.addEventListener('click', e => { if (!menu.contains(e.target)) close() })
  menu.addEventListener('focusout', e => { if (e.relatedTarget && !menu.contains(e.relatedTarget)) close() })
  document.addEventListener('keydown', e => {
    if (e.key !== 'Escape' || !menu.open) return
    close()
    menu.querySelector('summary').focus()
  })
  document.getElementById('nav-hamburger')?.addEventListener('click', close)
})()
