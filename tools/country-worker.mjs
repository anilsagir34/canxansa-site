// Optional Cloudflare Worker for a proxied canxansa.com/* route with GitHub Pages as origin.
export default {
  async fetch(request) {
    const response = await fetch(request)
    const country = request.cf?.country
    if (!country || country === 'XX' || country === 'T1' || request.method !== 'GET' ||
        response.status !== 200 || !response.headers.get('content-type')?.includes('text/html')) return response
    const output = new HTMLRewriter().on('script[src="/home/language.js"]', {
      element(node) { node.setAttribute('data-country', country) }
    }).transform(response)
    output.headers.set('Cache-Control','private, no-store')
    output.headers.delete('etag')
    return output
  }
}
