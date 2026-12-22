# RecordCreateResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message** | **str** | A message detailing the result of the operation. | [optional] 
**data** | **object** | The data payload of the response, if any. | [optional] 
**page_generation_warning** | **str** | Automatic page operation failed after record creation. Do not retry record creation. | [optional] 

## Example

```python
from caraer_client.models.record_create_response import RecordCreateResponse

# TODO update the JSON string below
json = "{}"
# create an instance of RecordCreateResponse from a JSON string
record_create_response_instance = RecordCreateResponse.from_json(json)
# print the JSON string representation of the object
print(RecordCreateResponse.to_json())

# convert the object into a dict
record_create_response_dict = record_create_response_instance.to_dict()
# create an instance of RecordCreateResponse from a dict
record_create_response_from_dict = RecordCreateResponse.from_dict(record_create_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


