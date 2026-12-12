import vm from 'node:vm'
import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
const script = readFileSync(new URL('../home/language.js', import.meta.url),'utf8')
function destination(zone,country,saved='',path='/',language='en-US') {
  const location=new URL(path,'https://canxansa.com')
  location.replace=u=>location.href=u.href
  const document={
    documentElement:{lang:path.startsWith('/tr/')?'tr':path.startsWith('/et/')?'et':'en'},
    currentScript:{dataset:{country}},
    addEventListener(){},
    querySelector(s){return {href:'https://canxansa.com'+(s.includes('"tr"')?'/tr/':s.includes('"et"')?'/et/':'/')}}
  }
  vm.runInNewContext(script,{URL,location,document,history:{replaceState(a,b,u){location.href=u.href}},
    localStorage:{getItem:()=>saved,setItem(){}},Intl:{DateTimeFormat:()=>({resolvedOptions:()=>({timeZone:zone})})},navigator:{language}})
  return location.href.replace(location.origin,'')
}
assert.equal(destination('Europe/Istanbul'),'/tr/')
assert.equal(destination('Europe/Berlin'),'/')
assert.equal(destination('Europe/Berlin','TR'),'/tr/')
assert.equal(destination('Europe/Istanbul','GB'),'/')
assert.equal(destination('Europe/Istanbul','TR','en'),'/')
assert.equal(destination('Asia/Tokyo','JP','tr'),'/tr/')
assert.equal(destination('Europe/Istanbul','TR','tr','/?lang=en'),'/')
assert.equal(destination('Europe/London','GB','en','/tr/'),'/tr/')
assert.equal(destination('Europe/London','TR','','/?utm_source=example#coverage'),'/tr/?utm_source=example#coverage')
assert.equal(destination('Europe/Tallinn','EE','','/','et-EE'),'/et/')
assert.equal(destination('Europe/Tallinn','EE','','/','de-DE'),'/')
assert.equal(destination('Europe/Istanbul','TR','et'),'/et/')
assert.equal(destination('Europe/Paris','FR','en','/et/'),'/et/')
assert.equal(destination('Europe/Istanbul','TR','','/?lang=et'),'/et/')
console.log('14 language selection checks passed')
