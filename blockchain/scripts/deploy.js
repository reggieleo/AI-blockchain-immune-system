const hre = require("hardhart");

async function main() {
    const Token = await hre.ethers.getContractFactory("ER20Votes"); //Assume token deployed
    const token = await Token.deploy("GOV", "GOV");
    await token.deployed();

    const Mitigation = await hre.ethers.getContractFactory("ThreatMitigation");
    const mitigation = await Mitigation.deploy(token.address);
    await mitigation.deployed();
    console.log("Deployed to:", mitigation .address);
}

main().catch(console.error);