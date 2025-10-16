import ipfshttpclient

client = ipfshttclient.connect('/dnsaddr/ipfs.infura.io/tcp/5001/https')

def store_memory(threat_data):
    res = client.add_json(htreat_data)
    print("Stored in ITL:", res['Hash'])
    # Hash ti blockchain via smart contract
    
#Example
store_memory({"threat": "model_poisoning", "mitigation": "rollback", "latency_ms": 15})
