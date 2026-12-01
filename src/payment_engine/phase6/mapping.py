"""Research-oriented mapping matrix (indicative; not a definitive standards mapping)."""
MAPPING_MATRIX = [
 {'pacs008_concept':'GrpHdr/MsgId','mt103_field':'20','canonical':'message_id','note':'Message/reference identifier; semantic and length differences require review'},
 {'pacs008_concept':'PmtId/TxId','mt103_field':'21','canonical':'transaction_id','note':'Transaction identifier; not always a direct equivalent'},
 {'pacs008_concept':'PmtId/EndToEndId','mt103_field':'Not a universal direct field','canonical':'end_to_end_id','note':'Keep separately; no assumed direct MT103 mapping'},
 {'pacs008_concept':'InstdAmt or IntrBkSttlmAmt + Ccy','mt103_field':'32A','canonical':'amount + currency','note':'Amount/date/currency composition differs'},
 {'pacs008_concept':'Dbtr','mt103_field':'50a variants','canonical':'debtor_name','note':'Party identification structures are not equivalent'},
 {'pacs008_concept':'Cdtr','mt103_field':'59a variants','canonical':'creditor_name','note':'Party identification structures are not equivalent'},
]
def get_mapping_matrix():
    return [dict(row) for row in MAPPING_MATRIX]
