if [ "${ftp_link} | rev | cut -c 1 | rev" != "/" ]; then #if "/" not present at the end of the variable
	ftp_link=$ftp_link"/" #add "/" at the end of variable
fi

It says: "The arguments to this comparison can never be equal. Make sure your syntax is correct."
So, what should I do? It complains at "!=".