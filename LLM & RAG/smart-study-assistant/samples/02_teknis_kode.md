# ADC Polling & Debounce Catatan
Pembacaan kanal ADC1 pada `PA0` menghasilkan nilai 12-bit (`0`–`4095`). Untuk menghindari pembacaan berulang saat tombol ditekan, gunakan `EXTI0` pada `PB0` dengan *software debounce* sederhana:

```c
if ((HAL_GetTick() - last_irq_tick) > 200) {
    last_irq_tick = HAL_GetTick();
    reset_requested = 1;
}