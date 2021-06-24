#!/bin/bash
start=$SECONDS
banner tool by OOF-GANG 
echo "`date`"
echo -n "What do you wanna make ? [system/vendor/both/vendorporting]: "
read -r kwd
case in $kwd
   system)
     echo "Porting a firmware system for you .. k"
     ;;
   vendor)
     echo "Patching vendor for you ... k"
     ;;
   both)
     echo "Porting and patching system and vendor for you .. k"
     ;;
   vendorporting)
     echo "Porting vendor from different device for you"
     echo "Make sure you have you device vendor in the device folder"
     ;;
esac

duration=$(( SECONDS - start ))
min="$(($duration/60))"
sec="$(($duration%60))"
echo "Time Taken $min minutes $sec seconds"
