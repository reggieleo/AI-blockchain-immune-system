const { create } = require('ipfs-http-client');
const ipfs = create({ host: 'ipfs.infura.io', port: 5001, protocol: 'https'});

async function storeThreatLog(log) {
    const { path } = await ipfs.add(JSON.stringify(log));
    console.log("ITL Hash:", path); // Hash to  blockchain for auditability
 }

 //Example: Store attack signature
 storeThreatLog({ signature: "polymorphic_payload", timestamp: Date.now() });