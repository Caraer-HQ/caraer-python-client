# EnvelopeReceipt


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**Receipt**](Receipt.md) |  | [optional] 

## Example

```python
from caraer_client.models.envelope_receipt import EnvelopeReceipt

# TODO update the JSON string below
json = "{}"
# create an instance of EnvelopeReceipt from a JSON string
envelope_receipt_instance = EnvelopeReceipt.from_json(json)
# print the JSON string representation of the object
print(EnvelopeReceipt.to_json())

# convert the object into a dict
envelope_receipt_dict = envelope_receipt_instance.to_dict()
# create an instance of EnvelopeReceipt from a dict
envelope_receipt_from_dict = EnvelopeReceipt.from_dict(envelope_receipt_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


