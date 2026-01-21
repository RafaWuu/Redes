cd ./src
cp ./custom_pox_l2.py ../pox/pox/forwarding
cd ../pox
sudo sudo ./pox.py forwarding.custom_pox_l2
rm -f ./pox/forwarding/custom_pox_l2.py