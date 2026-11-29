// CANXANSA shipment tracking data — ENCRYPTED at rest.
// Each record is AES-256-GCM encrypted with a key derived (PBKDF2-SHA256) from
// its own tracking code. Without the exact code, the payload is unreadable, so
// fetching this file no longer discloses customer data. Decryption happens in
// the browser only after the visitor enters a valid code (see track/index.html).
// NOTE: customer codes are 11 digits (10 random + check), so the offline
// brute-force space is ~10^10 instead of the old 6-digit ~10^5.
// Real confidentiality requires a backend (see research/tracking_system_plan.md).

// [7,3,1] tekrarli agirlik. Tek hane hatasini ve komsu hane yer degistirmesini yakalar.
function cxCheckDigit(digits){
  var w=[7,3,1],sum=0;
  for(var i=0;i<digits.length;i++)sum+=parseInt(digits[i])*w[i%3];
  return sum%10;
}

// 11 haneli musteri takip kodu: 10 hane + check digit. Bosluklu girilebilir: "7720 9975 165".
// Eski CX + 6 hane bicimi (Mayis 2026'daki iki teslim edilmis sevkiyat) 29 Kas 2026'da kaldirildi:
// 10^6 ihtimal tarayicida dakikalar icinde deneniyordu.
function cxValidate(input){
  var clean=input.toUpperCase().replace(/[\s-]/g,'');

  if(/^\d{11}$/.test(clean)){
    if(cxCheckDigit(clean.slice(0,10))!==parseInt(clean[10]))return null;
    return clean;
  }

  return null;
}

var CX_SALT_HEX="7df9738e2034f07f13023d7e35bd6cca";
var CX_ITER=200000;
var CX_RECORDS=[{"iv": "yDBW/E5enMJxIGT4", "ct": "2d2Tc0+bpw2wV2c1OUoItks/q2+l2L/iQwyczxZ4pDZ0FOOBqBGSG3lbmSNF5XP//RhxLqXWMQH0KMMrxRz3edUrRpo+/D4TmYxKYuKdbnlReKRybKo2uo3JDGqEriZc5Tge1eeop11GsI8TgI409PS0AHYO3wu1Ophm99tIe2aOaKTEL+E+Q6PHAbDgrYi9CnBiEBKsnbHfIyuWhDrFJJ1Z61tpfJu0k9FwCWtZyovwXW+jRb+lLdnV2aiRuX9JO5hkLpZocxuTJ7BfHKP3605Dp9mLG2vYSRnPpeuxYoQopUNH3ZfQrhYwdp4R7iD10COpCL1fOxPRbi7HP6XfkPvAvtOVKmYHIjg2dJ/+xCduV7kgn84MA8wm8Tw03zVEdcrzNzXk9aJEveQlpnsWBGJhGoSmhQnOE7WPqAgNx9zAtaj9VVLvmFYKHETwM27+j5lvKtZnvygyk8BpMOu7M9yGUZ1kympWb7nY1ainzgCLlgFlaI8cb8fj52EGIJcIVDveo30JwrGGPHI+LuF55fh7kvlZoW4JaZqldR9+fSMNHk8PlpniSoPDmABlYgcNmB7cBOl8hZ7DX3ztnh7azYtIUvV9iKFvmfH8yoYLBIFquCS2yPr8DbIGEK3KzDZvvPMExouhOsHuT4hM8xAVegC1AVS4Wg6p1ETn5PHLEJVVOSxVOpkDSI34QEuUXqSBpWb37oFOb317S+kUzVqHgfqOTf+EEBdwu/tKvBEg3VHapabuxtxEzI9hbDU6bOSvq8WXgHbDDgMTeEjis5PPflLPZKTDEI1Sb/uSo4R6jYCfkSjYOZ2Qhyj53RqyUwXcwct4BdovvTdfsJHwo9VVQVPBtKnGqLLnDSU7PVY/5q3KF8iR0eDcE0vk2aUrP9ZJvyRr5IQCxDvbJ5d1admDahHNV0I+VplRL/4ckMIghkESl4Qh5t/ZVfBTD+1rxQE1BNpgfTxKbKeM3E7fmV+fkwbs5RZKtFE/uEXe3S2Su6x1Knolz36ykRI74O0CVEAMmOBjJuOWQ2hnbTHxPUqRsvScherhDJkA0YRVW/I1HU0u2FEuhwc8H55Csc8251pGKRoobFaS0K7J8fMrwF3TaLL6WgiUJKXt6WuvKJrarPjoP12GqAcNb218NgvHJKpVyGiL4jol3jqOBB3Yc5O8bCfcrwTtM4NE7UzC7b/0CVbh9WulvkYDFxUc8z+Ujt2FYMaMfuojTRqwJ9uPtliJ5lbgRNbN7n+fyfu025sG3zMGmoD9ops8oGZwcloqglW6fPtJb805eOlVSbS6NzGZWOaWUCcgSBccqDl7XoHZOHEsm/ZSBs5b1264y1sIHlBJQNf0BTGKW+pDeSwkC9tpOwzsaf2ET7rXCVocpOOFng86rzniVSzow7lArvISx5/xuMh3qsLhHZmASWIlYDMQVwLPuA4eBOJnAWf5H+NArADeGAgqKddCq/JQ63B+9cu/nuMJnLhZD2AHABumSQ5NJ18UY4sI6huMxw2r44i33Uu39xN7/IURdGGKI9e6KY18nOQArqAy66aT5SCHT43xOG1ddCveOnBoklH0vHUMuqoRWdBj94NcHjA5Y7B4tNeL/65e5SAFzMme"}];

function _cxHexToBytes(h){var a=new Uint8Array(h.length/2);for(var i=0;i<a.length;i++)a[i]=parseInt(h.substr(i*2,2),16);return a;}
function _cxB64ToBytes(b){var s=atob(b),a=new Uint8Array(s.length);for(var i=0;i<s.length;i++)a[i]=s.charCodeAt(i);return a;}

// Returns a Promise resolving to the shipment record for a validated code,
// or null if no record matches (wrong/unknown code).
function cxLookup(id){
  if(!(window.crypto&&window.crypto.subtle))return Promise.reject(new Error('crypto unavailable'));
  var enc=new TextEncoder();
  return window.crypto.subtle.importKey('raw',enc.encode(id),'PBKDF2',false,['deriveKey']).then(function(km){
    return window.crypto.subtle.deriveKey({name:'PBKDF2',salt:_cxHexToBytes(CX_SALT_HEX),iterations:CX_ITER,hash:'SHA-256'},km,{name:'AES-GCM',length:256},false,['decrypt']);
  }).then(function(key){
    var i=0;
    function tryNext(){
      if(i>=CX_RECORDS.length)return Promise.resolve(null);
      var r=CX_RECORDS[i++];
      return window.crypto.subtle.decrypt({name:'AES-GCM',iv:_cxB64ToBytes(r.iv)},key,_cxB64ToBytes(r.ct))
        .then(function(pt){return JSON.parse(new TextDecoder().decode(pt));})
        .catch(function(){return tryNext();});
    }
    return tryNext();
  });
}
