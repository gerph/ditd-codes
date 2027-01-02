// CloudFront function for the web site, run on every request.
//
// S3 only returns files which are asked for by their exact names, so this does
// what a web server would: it finds the index.html of a directory, and sends
// other forms of an address to the right one.

var HOST = 'ditd-codes.org';

function handler(event) {
    var request = event.request;
    var uri = request.uri;

    // A code typed in lower case goes to its page, which is in capitals.
    var code = /^\/([hja-]{4})\/?$/i.exec(uri);
    if (code) {
        uri = '/' + code[1].toUpperCase() + '/';
    } else if (!/\/$|\.[^\/]*$/.test(uri)) {
        uri += '/';
    }

    // Everything wrong with the address is put right by a single redirect.
    if (uri !== request.uri || request.headers.host.value !== HOST) {
        return {
            statusCode: 301,
            statusDescription: 'Moved Permanently',
            headers: { location: { value: 'https://' + HOST + uri } }
        };
    }

    if (/\/$/.test(uri)) {
        request.uri = uri + 'index.html';
    }
    return request;
}
