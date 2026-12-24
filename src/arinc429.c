#include "arinc429.h"
#include <stddef.h>

uint32_t arinc429_popcount32(uint32_t word) {
    uint32_t count = 0U;
    while (word != 0U) {
        count += (word & 1U);
        word >>= 1U;
    }
    return count;
}

arinc429_status_t arinc429_decode(uint32_t raw_word, arinc429_word_t *out) {
    if (out == NULL) {
        return ARINC429_ERR_NULL_PTR;
    }

    out->raw_word = raw_word;
    out->label = (uint8_t)(raw_word & 0xFFU);
    out->sdi = (uint8_t)((raw_word >> 8U) & 0x03U);
    out->data = (raw_word >> 10U) & 0x7FFFFU;
    out->ssm = (uint8_t)((raw_word >> 29U) & 0x03U);
    out->parity_bit = (uint8_t)((raw_word >> 31U) & 0x01U);

    uint32_t ones = arinc429_popcount32(raw_word);
    out->parity_valid = ((ones & 1U) == 1U);

    return ARINC429_OK;
}
