#ifndef ARINC429_H
#define ARINC429_H

#include <stdbool.h>
#include <stdint.h>

typedef enum {
    ARINC429_OK = 0,
    ARINC429_ERR_NULL_PTR = 1
} arinc429_status_t;

typedef struct {
    uint32_t raw_word;
    uint8_t label;       /* Bits 1-8  (>> 0,  mask 0xFF)    */
    uint8_t sdi;         /* Bits 9-10 (>> 8,  mask 0x03)    */
    uint32_t data;       /* Bits 11-29(>> 10, mask 0x7FFFF) */
    uint8_t ssm;         /* Bits 30-31(>> 29, mask 0x03)    */
    uint8_t parity_bit;  /* Bit 32    (>> 31, mask 0x01)    */
    bool parity_valid;   /* true if popcount(raw_word) is odd */
} arinc429_word_t;

arinc429_status_t arinc429_decode(uint32_t raw_word, arinc429_word_t *out);
uint32_t arinc429_popcount32(uint32_t word);

#endif /* ARINC429_H */
