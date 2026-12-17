// Append this to the preserved handoff program on standard input for Node.
{
    const values = p.best.flat();
    const bytes = Buffer.alloc(2 * values.length);
    values.forEach((v,i)=>bytes.writeUInt16LE(v, 2*i));
    const hash = require('node:crypto').createHash('sha256').update(bytes).digest('hex');
    if (hash !== 'a909031b0f9b7a0e7de31206d9b9228c58fed65eece42735abdb7c672432cd89') {
        throw Error("Unexpected packing");
    }
    console.log("Packing digest",hash);
}
