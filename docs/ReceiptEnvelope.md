# ReceiptEnvelope


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**Receipt**](Receipt.md) |  | [optional] 

## Example

```python
from caraer_client.models.receipt_envelope import ReceiptEnvelope

# TODO update the JSON string below
json = "{}"
# create an instance of ReceiptEnvelope from a JSON string
receipt_envelope_instance = ReceiptEnvelope.from_json(json)
# print the JSON string representation of the object
print(ReceiptEnvelope.to_json())

# convert the object into a dict
receipt_envelope_dict = receipt_envelope_instance.to_dict()
# create an instance of ReceiptEnvelope from a dict
receipt_envelope_from_dict = ReceiptEnvelope.from_dict(receipt_envelope_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


