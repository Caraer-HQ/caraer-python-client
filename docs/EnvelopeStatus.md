# EnvelopeStatus


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**Status**](Status.md) |  | [optional] 

## Example

```python
from caraer_client.models.envelope_status import EnvelopeStatus

# TODO update the JSON string below
json = "{}"
# create an instance of EnvelopeStatus from a JSON string
envelope_status_instance = EnvelopeStatus.from_json(json)
# print the JSON string representation of the object
print(EnvelopeStatus.to_json())

# convert the object into a dict
envelope_status_dict = envelope_status_instance.to_dict()
# create an instance of EnvelopeStatus from a dict
envelope_status_from_dict = EnvelopeStatus.from_dict(envelope_status_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


